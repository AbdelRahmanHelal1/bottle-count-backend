from app.database.connection import SessionLocal
from app.database.models import CountResult
from app.vision.detector import count_bottles


def process_video(video_path,video_name):

    #  Process video and get counting results
    counter,duration=count_bottles(video_path)

    #  Calculate bottles per minute
    rat=counter/(duration/60) if duration > 0 else 0

    # Create database session
    db=SessionLocal()

    try:

        #  Create database record
        record=CountResult(
            video_name=video_name,
            bottle_count=counter,
            rate_per_minute=rat
        )

        db.add(record)
        db.commit()
        db.refresh(record)

        return record
    except Exception:
        db.rollback()
        raise
    finally :
        db.close()

