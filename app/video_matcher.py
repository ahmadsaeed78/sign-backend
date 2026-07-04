from app.videos import VIDEO_MAP


def get_video_sequence(words):

    result=[]

    for word in words:

        key=word.lower()

        if key in VIDEO_MAP:

            result.append({
                "word":key,
                "video":VIDEO_MAP[key]
            })

    return result