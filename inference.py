import cv2
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
from ultralytics import YOLO
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import matplotlib.pyplot as plt

# ---------------- Load Model ----------------
model_path = r"C:\Users\Lenovo\runs\detect\pill_v2_model\weights\best.pt"
model = YOLO(model_path)

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Advanced Pill Detection System")
root.geometry("900x650")


img_label = tk.Label(root)
img_label.pack(pady=10)

result_label = tk.Label(root, font=("Arial", 12, "bold"))
result_label.pack(pady=10)
confidence_label = tk.Label(root, font=("Arial", 12, "bold"),text="confidence")
confidence_label.pack(pady=10)
ConfidenceInput=tk.Scale(root,from_=0,to=100,orient="horizontal")
ConfidenceInput.set(25)
ConfidenceInput.pack(pady=10)
ImageAddress=""
# ---------------- Functions ----------------
def select_image():
    global ImageAddress
    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.png *.jpeg")]
    )
    if file_path:
        ImageAddress=file_path
def process_image(img_path):
    img = cv2.imread(img_path)
    Confidence=float(ConfidenceInput.get())/100
    results = model(img_path, conf=Confidence)

    full_count = 0
    empty_count = 0
    conf_full = []
    conf_empty = []
    y_centers = []

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            conf = float(box.conf[0])

            x1, y1, x2, y2 = map(int, box.xyxy[0])
            y_centers.append((y1 + y2) / 2)

            if cls == 0:  # Full
                color = (0, 255, 0)
                label = f"Full {conf:.2f}"
                full_count += 1
                conf_full.append(conf)

            elif cls == 1:  # Empty
                color = (0, 0, 255)
                label = f"Empty {conf:.2f}"
                empty_count += 1
                conf_empty.append(conf)

            else:
                continue

            cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)
            cv2.putText(
                img,
                label,
                (x1, y1 - 5),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                color,
                2
            )

    # -------- Show Image in GUI --------
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img_pil = Image.fromarray(img_rgb).resize((650, 400))
    img_tk = ImageTk.PhotoImage(img_pil)

    img_label.config(image=img_tk)
    img_label.image = img_tk

    # -------- Text Result --------
    result_label.config(
        text=f"Full Pills: {full_count}   |   Empty Slots: {empty_count}"
    )

    # -------- Charts --------
    # show_basic_charts(full_count, empty_count)
    # show_confidence_hist(conf_full, conf_empty)
    # show_health_score(full_count, empty_count)
    # show_vertical_distribution(y_centers)
    show_all_charts( full_count,
    empty_count,
    conf_full,
    conf_empty,
    y_centers)
# ---------------- Charts ----------------
# def show_basic_charts(full, empty):
#     plt.figure(figsize=(8,4))

#     plt.subplot(1,2,1)
#     plt.bar(["Full", "Empty"], [full, empty])
#     plt.title("Pill Count")

#     plt.subplot(1,2,2)
#     plt.pie([full, empty], labels=["Full", "Empty"], autopct="%1.1f%%")
#     plt.title("Distribution")

#     plt.tight_layout()
#     plt.show()
    
# def show_confidence_hist(conf_full, conf_empty):
#     plt.figure(figsize=(6,4))
#     plt.hist(conf_full, bins=10, alpha=0.7, label="Full")
#     plt.hist(conf_empty, bins=10, alpha=0.7, label="Empty")
#     plt.xlabel("Confidence")
#     plt.ylabel("Count")
#     plt.title("Confidence Distribution")
#     plt.legend()
#     plt.show()

# def show_health_score(full, empty):
#     total = full + empty
#     score = (full / total) * 100 if total > 0 else 0

#     plt.figure(figsize=(4,4))
#     plt.bar(["Health Score"], [score])
#     plt.ylim(0,100)
#     plt.ylabel("Percent")
#     plt.title("Blister Health Score")
#     plt.show()

# def show_vertical_distribution(y_centers):
#     if len(y_centers) == 0:
#         return

#     plt.figure(figsize=(5,4))
#     plt.hist(y_centers, bins=10)
#     plt.xlabel("Y Position")
#     plt.ylabel("Count")
#     plt.title("Vertical Distribution of Pills")
#     plt.show()
def show_all_charts(full, empty, conf_full, conf_empty, y_centers):
    graphsWindow=tk.Toplevel(root);
    graphsWindow.geometry("900x650")
    graphsWindow.title("Advanced Pill Detection System")
    graphsWindow.withdraw()
    # پاک کردن نمودار قبلی
    for widget in graphsWindow.winfo_children():
        widget.destroy()

    fig = Figure(figsize=(8, 6), dpi=100)

    ax1 = fig.add_subplot(221)
    ax2 = fig.add_subplot(222)
    ax3 = fig.add_subplot(223)
    ax4 = fig.add_subplot(224)

    # -------- Chart 1: Bar --------
    ax1.bar(["Full", "Empty"], [full, empty])
    ax1.set_title("Pill Count")

    # -------- Chart 2: Confidence --------
    ax2.hist(conf_full, bins=10, alpha=0.7, label="Full")
    ax2.hist(conf_empty, bins=10, alpha=0.7, label="Empty")
    ax2.set_title("Confidence Distribution")
    ax2.legend()

    # -------- Chart 3: Health Score --------
    total = full + empty
    score = (full / total) * 100 if total else 0
    ax3.bar(["Health"], [score])
    ax3.set_ylim(0, 100)
    ax3.set_title("Health Score (%)")

    # -------- Chart 4: Vertical --------
    if y_centers:
        ax4.hist(y_centers, bins=10)
    ax4.set_title("Vertical Distribution")

    fig.tight_layout()

    canvas = FigureCanvasTkAgg(fig, master=graphsWindow)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)
    graphsWindow.deiconify()

# ---------------- Button ----------------
def start():
    global ImageAddress
    if ImageAddress:
        process_image(ImageAddress)
btn = tk.Button(
    root,
    text="Select Image",
    command=select_image,
    font=("Arial", 13, "bold"),
    bg="#2c3e50",
    fg="white"
)
btn.pack(pady=15)
BtnSubmit=tk.Button(root,
    text="go",
    command=start,
    font=("Arial", 13, "bold"),
    bg="#2c3e50",
    fg="white")
BtnSubmit.pack(pady=15)
root.mainloop()
