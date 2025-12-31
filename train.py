model.train(
    data='data.yaml',
    epochs=150,    # تعداد دور بالا برای دیتای کم
    imgsz=640,
    batch=-1,      # انتخاب خودکار بهترین ظرفیت سیستم
    patience=20    # اگر پیشرفت نکرد متوقف نشود
)