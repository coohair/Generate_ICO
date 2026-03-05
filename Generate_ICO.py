import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageDraw
import os

class PNGtoICOCconverter:
    def __init__(self, root):
        self.root = root
        self.root.title("PNG 转 ICO 转换器")
        self.root.geometry("450x400")
        
        # 圆角半径变量
        self.corner_radius = tk.IntVar(value=20)
        
        # 设置界面元素
        self.setup_ui()
    
    def setup_ui(self):
        # 选择文件按钮
        tk.Label(self.root, text="圆角半径(像素):", font=("Microsoft YaHei", 10)).pack(pady=(10,0))
        
        # 圆角半径滑块
        tk.Scale(
            self.root, 
            from_=0, 
            to=100, 
            orient=tk.HORIZONTAL, 
            variable=self.corner_radius,
            font=("Microsoft YaHei", 10)
        ).pack(pady=(0,10))
        
        self.select_button = tk.Button(
            self.root, 
            text="选择 PNG 文件", 
            command=self.select_png_file,
            font=("Microsoft YaHei", 12),
            padx=10,
            pady=5
        )
        self.select_button.pack(pady=10)
        
        # 文件路径显示
        self.file_path_label = tk.Label(
            self.root, 
            text="未选择文件",
            font=("Microsoft YaHei", 10),
            wraplength=400
        )
        self.file_path_label.pack()
        
        # 预览标签
        self.preview_label = tk.Label(self.root)
        self.preview_label.pack(pady=10)
        
        # 转换按钮
        self.convert_button = tk.Button(
            self.root, 
            text="转换为 ICO", 
            command=self.convert_to_ico,
            font=("Microsoft YaHei", 12),
            padx=10,
            pady=5,
            state=tk.DISABLED
        )
        self.convert_button.pack(pady=10)
    
    def select_png_file(self):
        file_path = filedialog.askopenfilename(
            title="选择 PNG 文件",
            filetypes=[("PNG 文件", "*.png"), ("所有文件", "*.*")]
        )
        
        if file_path:
            self.selected_file = file_path
            self.file_path_label.config(text=file_path)
            self.convert_button.config(state=tk.NORMAL)
            
            # 显示预览
            self.show_preview(file_path)
    
    def show_preview(self, file_path):
        try:
            img = Image.open(file_path)
            img.thumbnail((100, 100))
            
            # 应用圆角
            rounded_img = self.apply_rounded_corners(img.copy(), self.corner_radius.get())
            
            # 显示预览
            from PIL import ImageTk
            preview_img = ImageTk.PhotoImage(rounded_img)
            self.preview_label.config(image=preview_img)
            self.preview_label.image = preview_img
            
        except Exception as e:
            messagebox.showerror("预览错误", f"无法生成预览:\n{str(e)}")
    
    def apply_rounded_corners(self, im, radius):
        """为图像添加圆角"""
        circle = Image.new('L', (radius * 2, radius * 2), 0)
        draw = ImageDraw.Draw(circle)
        draw.ellipse((0, 0, radius * 2, radius * 2), fill=255)
        
        alpha = Image.new('L', im.size, 255)
        w, h = im.size
        
        # 四个角的圆角处理
        alpha.paste(circle.crop((0, 0, radius, radius)), (0, 0))
        alpha.paste(circle.crop((radius, 0, radius * 2, radius)), (w - radius, 0))
        alpha.paste(circle.crop((0, radius, radius, radius * 2)), (0, h - radius))
        alpha.paste(circle.crop((radius, radius, radius * 2, radius * 2)), (w - radius, h - radius))
        
        im.putalpha(alpha)
        return im
    
    def convert_to_ico(self):
        if not hasattr(self, 'selected_file'):
            messagebox.showerror("错误", "请先选择 PNG 文件")
            return
        
        try:
            output_path = filedialog.asksaveasfilename(
                title="保存 ICO 文件",
                defaultextension=".ico",
                filetypes=[("ICO 文件", "*.ico")],
                initialfile=os.path.splitext(os.path.basename(self.selected_file))[0] + ".ico"
            )
            
            if not output_path:
                return
            
            # 打开原始图像
            img = Image.open(self.selected_file)
            
            # 应用圆角
            rounded_img = self.apply_rounded_corners(img.copy(), self.corner_radius.get())
            
            # 转换为ICO并保存
            rounded_img.save(
                output_path,
                format="ICO",
                sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)]
            )
            
            messagebox.showinfo("成功", f"ICO 文件已保存到:\n{output_path}")
            
        except Exception as e:
            messagebox.showerror("错误", f"转换失败:\n{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = PNGtoICOCconverter(root)
    root.mainloop()