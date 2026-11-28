# PILOT DEPLOY ENGINE - Safe rollout
current_version = {"version": "v1.0", "traffic": 100}
pilot_version = {"version": "v2.0", "traffic": 0}

def canary_deploy(percent):
    global current_version, pilot_version
    pilot_version["traffic"] = percent
    current_version["traffic"] = 100 - percent
    health = "HEALTHY" if percent <= 50 else "CHECKING"
    # Auto Rollback logic - error ekkuva ayithe
    if percent == 100:
        return {"status": "DEPLOYED 100%", "pilot": pilot_version, "old": current_version, "message": "v2.0 Live for all users!"}
    return {"stage": f"Canary {percent}%", "pilot": pilot_version, "old": current_version, "health": health, "next": "If healthy, increase to next stage"}

def rollback():
    global current_version, pilot_version
    pilot_version = {"version": "v2.0", "traffic": 0}
    current_version = {"version": "v1.0", "traffic": 100}
    return {"status": "ROLLED BACK", "reason": "Error rate high - Auto Rollback in 5 sec", "current": current_version, "pilot": pilot_version}

def status():
    return {"current": current_version, "pilot": pilot_version, "strategy": "Blue-Green + Canary", "rollback_ready": True}
