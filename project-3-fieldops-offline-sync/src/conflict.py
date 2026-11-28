# CONFLICT RESOLUTION - Iddaru okate file edit chesthe?
def resolve_conflict(local_version, server_version):
    # Last-Write-Wins + Vector Clock logic
    if local_version["timestamp"] > server_version["timestamp"]:
        return {"winner": "LOCAL", "merged": local_version, "reason": "Local is newer - Last Write Wins"}
    elif server_version["timestamp"] > local_version["timestamp"]:
        return {"winner": "SERVER", "merged": server_version, "reason": "Server is newer - Last Write Wins"}
    else:
        return {"winner": "MERGED", "merged": {**server_version, **local_version}, "reason": "Same time - Merged both"}
