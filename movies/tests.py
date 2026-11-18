from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

from movies.models import Movie, StreamingChannel

User = get_user_model()


class MovieApiTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='marco', password='password123')
        self.other_user = User.objects.create_user(username='luca', password='password123')
        self.channel = StreamingChannel.objects.create(name='Netflix')

    def test_movies_require_authentication(self):
        response = self.client.get('/api/v1/movies/')
        self.assertIn(response.status_code, [status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN])

    def test_token_login_and_crud_movie(self):
        login_res = self.client.post(
            '/api/v1/dj-rest-auth/login/',
            {'username': 'marco', 'password': 'password123'},
            format='json',
        )
        self.assertEqual(login_res.status_code, status.HTTP_200_OK)
        token = login_res.data['key']

        self.client.credentials(HTTP_AUTHORIZATION=f'Token {token}')
        create_res = self.client.post(
            '/api/v1/movies/',
            {
                'title': 'Il Padrino',
                'subtitle': '',
                'director': 'Francis Ford Coppola',
                'description': 'Classico del cinema',
                'streaming_channel': self.channel.id,
            },
            format='json',
        )
        self.assertEqual(create_res.status_code, status.HTTP_201_CREATED)
        movie_id = create_res.data['id']

        list_res = self.client.get('/api/v1/movies/')
        self.assertEqual(list_res.status_code, status.HTTP_200_OK)
        self.assertEqual(len(list_res.data), 1)
        self.assertEqual(list_res.data[0]['streaming_channel'], self.channel.id)

        update_res = self.client.put(
            f'/api/v1/movies/{movie_id}/',
            {
                'title': 'Il Padrino - Parte II',
                'subtitle': '',
                'director': 'Francis Ford Coppola',
                'description': 'Secondo capitolo',
                'streaming_channel': self.channel.id,
            },
            format='json',
        )
        self.assertEqual(update_res.status_code, status.HTTP_200_OK)

        delete_res = self.client.delete(f'/api/v1/movies/{movie_id}/')
        self.assertEqual(delete_res.status_code, status.HTTP_204_NO_CONTENT)

    def test_non_owner_cannot_delete_movie(self):
        movie = Movie.objects.create(
            title='La vita è bella',
            director='Roberto Benigni',
            description='Film drammatico',
            owner=self.user,
            streaming_channel=self.channel,
        )
        self.client.force_authenticate(user=self.other_user)
        response = self.client.delete(f'/api/v1/movies/{movie.id}/')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_channels_read_only_for_standard_user(self):
        self.client.force_authenticate(user=self.user)
        get_res = self.client.get('/api/v1/streaming-channels/')
        self.assertEqual(get_res.status_code, status.HTTP_200_OK)

        post_res = self.client.post('/api/v1/streaming-channels/', {'name': 'Disney+'}, format='json')
        self.assertEqual(post_res.status_code, status.HTTP_403_FORBIDDEN)
