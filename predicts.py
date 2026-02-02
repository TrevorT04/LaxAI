from ultralytics import YOLO

model = YOLO('C:\\Users\\trevo\\Desktop\\LaxAI\\models\\best.pt')

results = model.predict('C:\\Users\\trevo\\Desktop\\LaxAI\\Man Up Possession by Christopher Newport.MP4' ,save=True)
print(results[0])
for box in results[0].boxes:
    print(box)