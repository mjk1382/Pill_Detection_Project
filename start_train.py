from ultralytics import YOLO

if __name__ == '__main__':
    model = YOLO('yolov8n.pt') 

    # شروع آموزش
    model.train(
        data='data.yaml', 
        epochs=100,        
        imgsz=640,         
        name='pill_v2_model', 
        augment=True      
    )