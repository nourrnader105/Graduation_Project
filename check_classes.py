from ultralytics import YOLO

# تحميل الموديل بتاعك
model = YOLO('best.pt')

# طباعة أسماء كل الإشارات اللي الموديل عارفها
print(model.names)