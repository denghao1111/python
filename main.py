import tkinter as tk
from tkinter import ttk, messagebox
import datetime


class PersonalInfoForm:
    def __init__(self, root):
        # 设置主窗口
        self.root = root
        self.root.title("个人信息收集表单")
        self.root.geometry("500x450")
        self.root.resizable(True, True)

        # 配置样式
        self.style = ttk.Style()
        self.style.configure("TLabel", font=("SimHei", 10))
        self.style.configure("TButton", font=("SimHei", 10))
        self.style.configure("TEntry", font=("SimHei", 10))
        self.style.configure("TCheckbutton", font=("SimHei", 10))

        # 创建主框架
        self.main_frame = ttk.Frame(root, padding="20")
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        # 初始化变量
        self.name_var = tk.StringVar()
        self.age_var = tk.StringVar()
        self.gender_var = tk.StringVar(value="male")
        self.email_var = tk.StringVar()
        self.hobby_vars = {
            "reading": tk.BooleanVar(),
            "sports": tk.BooleanVar(),
            "music": tk.BooleanVar(),
            "travel": tk.BooleanVar()
        }
        self.education_var = tk.StringVar(value="high_school")

        # 创建界面组件
        self.create_widgets()

    def create_widgets(self):
        # 标题
        title_label = ttk.Label(
            self.main_frame,
            text="个人信息表单",
            font=("SimHei", 16, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=10)

        # 姓名
        ttk.Label(self.main_frame, text="姓名:").grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Entry(self.main_frame, textvariable=self.name_var, width=30).grid(row=1, column=1, sticky=tk.W, pady=5)

        # 年龄
        ttk.Label(self.main_frame, text="年龄:").grid(row=2, column=0, sticky=tk.W, pady=5)
        age_frame = ttk.Frame(self.main_frame)
        age_frame.grid(row=2, column=1, sticky=tk.W, pady=5)
        ttk.Entry(age_frame, textvariable=self.age_var, width=10).pack(side=tk.LEFT)
        ttk.Label(age_frame, text="岁").pack(side=tk.LEFT, padx=5)

        # 性别
        ttk.Label(self.main_frame, text="性别:").grid(row=3, column=0, sticky=tk.W, pady=5)
        gender_frame = ttk.Frame(self.main_frame)
        gender_frame.grid(row=3, column=1, sticky=tk.W, pady=5)
        ttk.Radiobutton(gender_frame, text="男", variable=self.gender_var, value="male").pack(side=tk.LEFT, padx=10)
        ttk.Radiobutton(gender_frame, text="女", variable=self.gender_var, value="female").pack(side=tk.LEFT)

        # 邮箱
        ttk.Label(self.main_frame, text="邮箱:").grid(row=4, column=0, sticky=tk.W, pady=5)
        ttk.Entry(self.main_frame, textvariable=self.email_var, width=30).grid(row=4, column=1, sticky=tk.W, pady=5)

        # 教育程度
        ttk.Label(self.main_frame, text="教育程度:").grid(row=5, column=0, sticky=tk.W, pady=5)
        education_frame = ttk.Frame(self.main_frame)
        education_frame.grid(row=5, column=1, sticky=tk.W, pady=5)
        ttk.Combobox(
            education_frame,
            textvariable=self.education_var,
            values=["high_school", "college", "bachelor", "master", "phd"],
            width=27
        ).pack()

        # 爱好
        ttk.Label(self.main_frame, text="爱好:").grid(row=6, column=0, sticky=tk.NW, pady=5)
        hobby_frame = ttk.Frame(self.main_frame)
        hobby_frame.grid(row=6, column=1, sticky=tk.W, pady=5)

        ttk.Checkbutton(hobby_frame, text="阅读", variable=self.hobby_vars["reading"]).pack(anchor=tk.W)
        ttk.Checkbutton(hobby_frame, text="运动", variable=self.hobby_vars["sports"]).pack(anchor=tk.W)
        ttk.Checkbutton(hobby_frame, text="音乐", variable=self.hobby_vars["music"]).pack(anchor=tk.W)
        ttk.Checkbutton(hobby_frame, text="旅行", variable=self.hobby_vars["travel"]).pack(anchor=tk.W)

        # 按钮
        button_frame = ttk.Frame(self.main_frame)
        button_frame.grid(row=7, column=0, columnspan=2, pady=20)

        ttk.Button(button_frame, text="提交", command=self.submit_form).pack(side=tk.LEFT, padx=10)
        ttk.Button(button_frame, text="重置", command=self.reset_form).pack(side=tk.LEFT, padx=10)
        ttk.Button(button_frame, text="退出", command=self.root.quit).pack(side=tk.LEFT, padx=10)

        # 添加状态标签
        self.status_var = tk.StringVar(value="请填写个人信息")
        ttk.Label(self.main_frame, textvariable=self.status_var, foreground="blue").grid(
            row=8, column=0, columnspan=2, pady=10
        )

        # 设置网格权重，使界面可缩放
        self.main_frame.columnconfigure(1, weight=1)
        for i in range(9):
            self.main_frame.rowconfigure(i, weight=1)

    def submit_form(self):
        """处理表单提交"""
        # 简单验证
        if not self.name_var.get().strip():
            messagebox.showerror("错误", "请输入姓名")
            return

        if not self.age_var.get().strip().isdigit():
            messagebox.showerror("错误", "请输入有效的年龄")
            return

        # 收集表单数据
        name = self.name_var.get()
        age = self.age_var.get()
        gender = "男" if self.gender_var.get() == "male" else "女"
        email = self.email_var.get()

        education_map = {
            "high_school": "高中",
            "college": "专科",
            "bachelor": "本科",
            "master": "硕士",
            "phd": "博士"
        }
        education = education_map.get(self.education_var.get(), self.education_var.get())

        hobbies = [key for key, var in self.hobby_vars.items() if var.get()]
        hobby_text = ", ".join(hobbies) if hobbies else "无"

        # 显示提交结果
        result = (f"提交成功！\n\n"
                  f"姓名: {name}\n"
                  f"年龄: {age}\n"
                  f"性别: {gender}\n"
                  f"邮箱: {email}\n"
                  f"教育程度: {education}\n"
                  f"爱好: {hobby_text}\n"
                  f"提交时间: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

        messagebox.showinfo("提交结果", result)
        self.status_var.set(f"信息已提交 - {datetime.datetime.now().strftime('%H:%M:%S')}")

    def reset_form(self):
        """重置表单"""
        self.name_var.set("")
        self.age_var.set("")
        self.gender_var.set("male")
        self.email_var.set("")
        self.education_var.set("high_school")
        for var in self.hobby_vars.values():
            var.set(False)
        self.status_var.set("表单已重置")


if __name__ == "__main__":
    root = tk.Tk()
    # 确保中文显示正常
    root.option_add("*Font", "SimHei 10")
    app = PersonalInfoForm(root)
    root.mainloop()
