from rest_framework import serializers

from movies.models import Movie, StreamingChannel


class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = ['id', 'title', 'subtitle', 'director', 'description', 'streaming_channel']


class StreamingChannelSerializer(serializers.ModelSerializer):
    class Meta:
        model = StreamingChannel
        fields = ['id', 'name']
