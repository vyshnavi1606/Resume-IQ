import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from analyzer import analyze


# =====================================================
# WINDOW
# =====================================================

window = tk.Tk()
window.title("ResumeIQ")
window.geometry("950x800")
window.minsize(800, 650)
window.configure(bg="#F5F7FA")
window.resizable(True, True)

selected_file = ""


# =====================================================
# SCROLLABLE MAIN WINDOW
# =====================================================

canvas = tk.Canvas(
    window,
    bg="#F5F7FA",
    highlightthickness=0
)

main_scrollbar = tk.Scrollbar(
    window,
    orient="vertical",
    command=canvas.yview
)

scrollable_frame = tk.Frame(
    canvas,
    bg="#F5F7FA"
)

canvas_window = canvas.create_window(
    (0, 0),
    window=scrollable_frame,
    anchor="nw"
)

canvas.configure(
    yscrollcommand=main_scrollbar.set
)


def update_scroll_region(event):
    canvas.configure(
        scrollregion=canvas.bbox("all")
    )


scrollable_frame.bind(
    "<Configure>",
    update_scroll_region
)


def resize_frame(event):
    canvas.itemconfig(
        canvas_window,
        width=event.width
    )


canvas.bind(
    "<Configure>",
    resize_frame
)


canvas.pack(
    side="left",
    fill="both",
    expand=True
)

main_scrollbar.pack(
    side="right",
    fill="y"
)


# =====================================================
# MOUSE WHEEL SCROLLING
# =====================================================

def scroll_with_mouse(event):
    canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )


canvas.bind_all(
    "<MouseWheel>",
    scroll_with_mouse
)


# =====================================================
# UPLOAD RESUME
# =====================================================

def upload_resume():

    global selected_file

    selected_file = filedialog.askopenfilename(
        title="Select Resume",
        filetypes=[("PDF Files", "*.pdf")]
    )

    if selected_file:

        file_label.config(
            text="Selected: " + selected_file.split("/")[-1],
            fg="green"
        )

        status.config(
            text="Resume uploaded successfully"
        )


# =====================================================
# ANALYZE RESUME
# =====================================================

def analyze_resume():

    if selected_file == "":

        messagebox.showwarning(
            "Warning",
            "Please upload a resume first."
        )

        return

    job_description = text_box.get(
        "1.0",
        tk.END
    ).strip()

    if job_description == "":

        messagebox.showwarning(
            "Warning",
            "Please paste the Job Description."
        )

        return

    (
        match,
        found,
        missing,
        ats_score,
        ats_checks,
        ats_suggestions
    ) = analyze(
        selected_file,
        job_description
    )

    # -------------------------
    # Update Progress Bars
    # -------------------------

    resume_progress["value"] = match

    resume_match_label.config(
        text=f"Resume Match : {match:.2f}%"
    )

    ats_progress["value"] = ats_score

    ats_label.config(
        text=f"ATS Score : {ats_score}%"
    )

    status.config(
        text="Analysis Complete ✅"
    )

    # -------------------------
    # Create Report
    # -------------------------

    report = ""

    report += "==============================\n"
    report += "        RESUME ANALYSIS\n"
    report += "==============================\n\n"

    report += f"Resume Match : {match:.2f}%\n"
    report += f"ATS Score    : {ats_score}/100\n\n"

    report += "✅ Skills Found\n"
    report += "------------------------------\n"

    if found:

        for skill in found:
            report += f"✔ {skill}\n"

    else:

        report += "None\n"

    report += "\n❌ Missing Skills\n"
    report += "------------------------------\n"

    if missing:

        for skill in missing:
            report += f"✖ {skill}\n"

    else:

        report += "None\n"

    report += "\n🤖 ATS Checks Passed\n"
    report += "------------------------------\n"

    if ats_checks:

        for item in ats_checks:
            report += f"✔ {item}\n"

    else:

        report += "None\n"

    report += "\n💡 ATS Suggestions\n"
    report += "------------------------------\n"

    if ats_suggestions:

        for item in ats_suggestions:
            report += f"• {item}\n"

    else:

        report += (
            "Excellent! Your resume looks ATS friendly.\n"
        )

    # -------------------------
    # Display Report
    # -------------------------

    result_box.config(
        state="normal"
    )

    result_box.delete(
        "1.0",
        tk.END
    )

    result_box.insert(
        tk.END,
        report
    )

    result_box.config(
        state="disabled"
    )


# =====================================================
# CLEAR ALL
# =====================================================

def clear_all():

    global selected_file

    selected_file = ""

    file_label.config(
        text="No Resume Selected",
        fg="black"
    )

    text_box.delete(
        "1.0",
        tk.END
    )

    result_box.config(
        state="normal"
    )

    result_box.delete(
        "1.0",
        tk.END
    )

    result_box.config(
        state="disabled"
    )

    resume_progress["value"] = 0

    ats_progress["value"] = 0

    resume_match_label.config(
        text="Resume Match : 0%"
    )

    ats_label.config(
        text="ATS Score : 0%"
    )

    status.config(
        text="Ready"
    )


# =====================================================
# TITLE
# =====================================================

title = tk.Label(
    scrollable_frame,
    text="ResumeIQ",
    font=("Arial", 28, "bold"),
    fg="#1565C0",
    bg="#F5F7FA"
)

title.pack(
    pady=(20, 5)
)


subtitle = tk.Label(
    scrollable_frame,
    text="Resume Match & ATS Friendliness Analyzer",
    font=("Arial", 12),
    fg="gray",
    bg="#F5F7FA"
)

subtitle.pack(
    pady=(0, 20)
)


# =====================================================
# RESUME MATCH
# =====================================================

resume_match_label = tk.Label(
    scrollable_frame,
    text="Resume Match : 0%",
    font=("Arial", 12, "bold"),
    bg="#F5F7FA"
)

resume_match_label.pack(
    pady=(5, 2)
)


resume_progress = ttk.Progressbar(
    scrollable_frame,
    orient="horizontal",
    length=500,
    mode="determinate"
)

resume_progress.pack()


# =====================================================
# ATS SCORE
# =====================================================

ats_label = tk.Label(
    scrollable_frame,
    text="ATS Score : 0%",
    font=("Arial", 12, "bold"),
    bg="#F5F7FA"
)

ats_label.pack(
    pady=(10, 2)
)


ats_progress = ttk.Progressbar(
    scrollable_frame,
    orient="horizontal",
    length=500,
    mode="determinate"
)

ats_progress.pack(
    pady=(0, 15)
)


# =====================================================
# UPLOAD BUTTON
# =====================================================

upload_button = tk.Button(
    scrollable_frame,
    text="📂 Upload Resume",
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    activebackground="#45A049",
    width=20,
    command=upload_resume
)

upload_button.pack(
    pady=5
)


# =====================================================
# SELECTED FILE
# =====================================================

file_label = tk.Label(
    scrollable_frame,
    text="No Resume Selected",
    font=("Arial", 10),
    bg="#F5F7FA"
)

file_label.pack(
    pady=10
)


# =====================================================
# JOB DESCRIPTION LABEL
# =====================================================

job_label = tk.Label(
    scrollable_frame,
    text="Paste Job Description",
    font=("Arial", 14, "bold"),
    bg="#F5F7FA"
)

job_label.pack()


# =====================================================
# JOB DESCRIPTION BOX
# =====================================================

text_box = tk.Text(
    scrollable_frame,
    width=90,
    height=6,
    font=("Arial", 11),
    wrap="word"
)

text_box.pack(
    pady=10
)


# =====================================================
# BUTTON FRAME
# =====================================================

button_frame = tk.Frame(
    scrollable_frame,
    bg="#F5F7FA"
)

button_frame.pack(
    pady=10
)


analyze_button = tk.Button(
    button_frame,
    text="🔍 Analyze",
    font=("Arial", 11, "bold"),
    bg="#2196F3",
    fg="white",
    width=15,
    command=analyze_resume
)

analyze_button.grid(
    row=0,
    column=0,
    padx=10
)


clear_button = tk.Button(
    button_frame,
    text="🗑 Clear",
    font=("Arial", 11, "bold"),
    bg="#F44336",
    fg="white",
    width=15,
    command=clear_all
)

clear_button.grid(
    row=0,
    column=1,
    padx=10
)


# =====================================================
# RESULT LABEL
# =====================================================

result_label = tk.Label(
    scrollable_frame,
    text="Analysis Report",
    font=("Arial", 16, "bold"),
    fg="#1565C0",
    bg="#F5F7FA"
)

result_label.pack(
    pady=(20, 5)
)


# =====================================================
# RESULT FRAME
# =====================================================

result_frame = tk.Frame(
    scrollable_frame,
    bg="#F5F7FA"
)

result_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)


# =====================================================
# RESULT SCROLLBAR
# =====================================================

result_scrollbar = tk.Scrollbar(
    result_frame,
    orient="vertical"
)


result_box = tk.Text(
    result_frame,
    width=90,
    height=15,
    font=("Consolas", 11),
    wrap="word",
    state="disabled",
    yscrollcommand=result_scrollbar.set
)


result_scrollbar.config(
    command=result_box.yview
)


result_box.pack(
    side="left",
    fill="both",
    expand=True
)


result_scrollbar.pack(
    side="right",
    fill="y"
)


# =====================================================
# STATUS BAR
# =====================================================

status = tk.Label(
    scrollable_frame,
    text="Ready",
    anchor="w",
    bg="#1565C0",
    fg="white",
    padx=10
)

status.pack(
    fill="x",
    pady=(10, 0)
)


# =====================================================
# MAIN LOOP
# =====================================================

window.mainloop()