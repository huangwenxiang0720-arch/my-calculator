import tkinter as tk

# ============================================================
# 第一步：创建主窗口
# ============================================================
root = tk.Tk()
root.title("我的第一个计算器")
root.geometry("320x420")
root.resizable(False, False)
root.configure(bg="#1c1c1c")

# ============================================================
# 第二步：创建显示屏幕
# ============================================================
display = tk.Entry(
    root,
    font=("Consolas", 28),
    justify="right",
    bg="#1c1c1c",
    fg="white",
    bd=0,
    insertbackground="white",
)
display.pack(pady=(20, 10), padx=20, fill="x")

# ============================================================
# 第三步：按钮布局定义
#   每行 4 个按钮，共 5 行
# ============================================================
buttons = [
    ["C", "(", ")",  "÷"],
    ["7", "8", "9",  "×"],
    ["4", "5", "6",  "−"],
    ["1", "2", "3",  "+"],
    ["0", ".", "⌫", "="],
]

# ============================================================
# 第四步：按钮点击逻辑
# ============================================================
def on_click(text):
    """用户点击按钮时执行"""
    current = display.get()

    if text == "C":
        # 清空屏幕
        display.delete(0, tk.END)

    elif text == "⌫":
        # 删除最后一个字符
        display.delete(len(current) - 1, tk.END)

    elif text == "=":
        # 计算结果
        try:
            # 把显示的符号替换为 Python 能计算的符号
            expr = current.replace("×", "*").replace("÷", "/").replace("−", "-")
            result = eval(expr)
            display.delete(0, tk.END)
            display.insert(0, str(result))
        except:
            display.delete(0, tk.END)
            display.insert(0, "错误")

    else:
        # 普通数字和运算符：追加到屏幕
        display.insert(tk.END, text)


# ============================================================
# 第五步：把按钮画到窗口上
# ============================================================
# 按钮颜色配置
color_map = {
    "C":   ("#d9534f", "white"),   # 红色
    "=":   ("#5cb85c", "white"),   # 绿色
    "÷":   ("#f0ad4e", "white"),   # 橙色
    "×":   ("#f0ad4e", "white"),
    "−":   ("#f0ad4e", "white"),
    "+":   ("#f0ad4e", "white"),
    "(":   ("#f0ad4e", "white"),
    ")":   ("#f0ad4e", "white"),
}

DEFAULT_BG = "#333333"   # 数字按钮：深灰
DEFAULT_FG = "white"

for row in buttons:
    frame = tk.Frame(root, bg="#1c1c1c")
    frame.pack(pady=2)
    for text in row:
        bg, fg = color_map.get(text, (DEFAULT_BG, DEFAULT_FG))
        btn = tk.Button(
            frame,
            text=text,
            font=("Microsoft YaHei", 14, "bold"),
            width=5,
            height=2,
            bg=bg,
            fg=fg,
            bd=0,
            activebackground="#555555",
            activeforeground="white",
            command=lambda t=text: on_click(t),
        )
        btn.pack(side="left", padx=2)

# ============================================================
# 第六步：启动窗口
# ============================================================
root.mainloop()
