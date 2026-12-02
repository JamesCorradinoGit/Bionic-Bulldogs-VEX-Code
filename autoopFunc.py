# Robot configuration code
# AI Vision Color Descriptions
ai_vision_11__redCone = Colordesc(1, 213, 26, 48, 15, 0.4)
ai_vision_11__blueCone = Colordesc(2, 51, 178, 232, 12, 0.28)
ai_vision_11__yellowCone = Colordesc(3, 228, 230, 112, 20, 0.21)
# AI Vision Code Descriptions
ai_vision_11 = AiVision(Ports.PORT11, ai_vision_11__redCone, ai_vision_11__blueCone, ai_vision_11__yellowCone)

def findAprilTags() -> int:
    snapshot_objects = ai_vision_11.take_snapshot(AiVision.ALL_TAGS);
    if snapshot_objects and len(snapshot_objects) > 0:
        return (snapshot_objects[0].id)
    return 

def findColCone(col:str):
    tagNum:float
    if col == "red":
        ai_objects = ai_vision_11.take_snapshot(ai_vision_11__redCone)
    elif col == "blue":
        ai_objects = ai_vision_11.take_snapshot(ai_vision_11__blueCone)
    elif col == "yellow":
        ai_objects = ai_vision_11.take_snapshot(ai_vision_11__yellowCone)
    else:
        return
    brain.screen.print(ai_objects)
    brain.screen.next_row()
