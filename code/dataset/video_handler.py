class VideoHandler:
    def __init__(self, video_path, video_name):
        self.video_path = video_path
        self.video_name = video_name

    def __repr__(self):
        return str(self)

    def __str__(self):
        return f"VideoHandler<{self.video_name}>"