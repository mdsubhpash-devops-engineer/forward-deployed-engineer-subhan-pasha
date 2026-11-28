# OFFLINE QUEUE - Internet lenappudu kuda pani aagadu
offline_queue = []

def add_to_queue(worker_id, task, data):
    import time
    item = {"id": len(offline_queue)+1, "worker_id": worker_id, "task": task, "data": data, "timestamp": int(time.time()), "status": "PENDING", "synced": False}
    offline_queue.append(item)
    return item

def get_queue():
    return offline_queue

def sync_all():
    synced = 0
    for item in offline_queue:
        if not item["synced"]:
            item["synced"] = True
            item["status"] = "SYNCED"
            synced += 1
    return {"synced_count": synced, "total": len(offline_queue), "pending": len(offline_queue)-synced}
