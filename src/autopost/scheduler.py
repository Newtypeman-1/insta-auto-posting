import json
from datetime import datetime

from autopost.errors import AccountError, PublishError
from autopost.validation import problems


def run_due(queue_path, publisher, now, max_posts=1):
    """예약 시각이 지난 글을 게시한다. 요청이 몰리지 않게 한 번 실행에 최대 max_posts건만 인스타그램에 보낸다."""
    posts = json.loads(queue_path.read_text(encoding="utf-8"))
    sent = 0
    try:
        for post in posts:
            if post.get("status") in ("posted", "failed"):
                continue
            found = problems(post)
            if found:
                post["status"] = "failed"
                post["error"] = "; ".join(found)
                continue
            if sent < max_posts and datetime.fromisoformat(post["scheduled_at"]) <= now:
                sent += 1
                try:
                    post["media_id"] = publisher.publish(post["image_url"], post["caption"])
                    post["status"] = "posted"
                except AccountError:
                    raise
                except PublishError as error:
                    post["status"] = "failed"
                    post["error"] = str(error)
    finally:
        queue_path.write_text(json.dumps(posts, ensure_ascii=False, indent=2), encoding="utf-8")
