import pandas as pd
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import matplotlib.pyplot as plt


# ============================================================
# DATA DETECTIVE AGENT
# PROFESSIONAL GUI VERSION
# ============================================================

data = None


# ============================================================
# PROFESSIONAL THEME COLORS
# ============================================================

BG_COLOR = "#1E293B"
CARD_COLOR = "#334155"
HEADER_COLOR = "#0F172A"
ACCENT_COLOR = "#38BDF8"
SUCCESS_COLOR = "#22C55E"
TEXT_COLOR = "#F8FAFC"
MUTED_TEXT = "#CBD5E1"
OUTPUT_COLOR = "#111827"


# ============================================================
# LOAD SELECTED CSV FILE
# ============================================================

def load_file():

    global data

    filename = file_choice.get()

    if not filename:
        messagebox.showwarning(
            "No File Selected",
            "Please select a CSV file first."
        )
        return

    try:

        data = pd.read_csv(filename)

        show_file_info(filename)

    except FileNotFoundError:

        messagebox.showerror(
            "File Not Found",
            f"Could not find {filename}.\n\n"
            "Make sure the file is in the same folder as this program."
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            f"Could not load the file.\n\n{e}"
        )


# ============================================================
# UPLOAD ANY CSV FILE
# ============================================================

def upload_file():

    global data

    filename = filedialog.askopenfilename(
        title="Select CSV File",
        filetypes=[
            ("CSV Files", "*.csv"),
            ("All Files", "*.*")
        ]
    )

    if not filename:
        return

    try:

        data = pd.read_csv(filename)

        show_file_info(filename)

    except Exception as e:

        messagebox.showerror(
            "Upload Error",
            f"Could not read the selected file.\n\n{e}"
        )


# ============================================================
# SHOW FILE INFORMATION
# ============================================================

def show_file_info(filename):

    output_box.delete("1.0", tk.END)

    output_box.insert(
        tk.END,
        "DATASET SUCCESSFULLY LOADED\n",
        "heading"
    )

    output_box.insert(
        tk.END,
        "\n"
        f"File: {filename}\n"
        f"Rows: {len(data)}\n"
        f"Columns: {len(data.columns)}\n"
        f"Dataset Shape: {data.shape}\n\n"
    )

    output_box.insert(
        tk.END,
        "AVAILABLE COLUMNS\n",
        "subheading"
    )

    for index, column in enumerate(data.columns, start=1):

        output_box.insert(
            tk.END,
            f"  {index}. {column}\n"
        )

    update_column_lists()

    status_label.config(
        text=f"● Dataset loaded successfully"
    )


# ============================================================
# CHECK DATA
# ============================================================

def check_data():

    if data is None:

        messagebox.showwarning(
            "Dataset Required",
            "Please load or upload a CSV dataset first."
        )

        return False

    return True


# ============================================================
# SHOW DATA
# ============================================================

def show_data():

    if not check_data():
        return

    output_box.delete("1.0", tk.END)

    output_box.insert(
        tk.END,
        "DATA PREVIEW\n\n",
        "heading"
    )

    output_box.insert(
        tk.END,
        data.head(100).to_string(index=False)
    )


# ============================================================
# MISSING VALUES
# ============================================================

def show_missing():

    if not check_data():
        return

    output_box.delete("1.0", tk.END)

    missing = data.isnull().sum()
    total_missing = missing.sum()

    output_box.insert(
        tk.END,
        "MISSING VALUES ANALYSIS\n\n",
        "heading"
    )

    output_box.insert(
        tk.END,
        missing.to_string()
    )

    output_box.insert(
        tk.END,
        f"\n\nTotal Missing Values: {total_missing}",
        "highlight"
    )


# ============================================================
# DATASET INFORMATION
# ============================================================

def count_rows():

    if not check_data():
        return

    output_box.delete("1.0", tk.END)

    output_box.insert(
        tk.END,
        "DATASET INFORMATION\n\n",
        "heading"
    )

    output_box.insert(
        tk.END,
        f"Total Rows       : {len(data)}\n"
        f"Total Columns    : {len(data.columns)}\n"
        f"Dataset Shape    : {data.shape}\n"
        f"Duplicate Rows   : {data.duplicated().sum()}\n"
        f"Memory Usage     : "
        f"{data.memory_usage(deep=True).sum():,} bytes"
    )


# ============================================================
# CLEAN DATA
# ============================================================

def clean_data():

    global data

    if not check_data():
        return

    rows_before = len(data)
    missing_before = data.isnull().sum().sum()
    duplicates = data.duplicated().sum()

    # Clean text columns
    for column in data.select_dtypes(
        include=["object", "string"]
    ).columns:

        data[column] = (
            data[column]
            .astype("string")
            .str.strip()
        )

        data[column] = data[column].replace(
            "",
            pd.NA
        )

    # Fill numeric missing values
    numeric_columns = data.select_dtypes(
        include="number"
    ).columns

    for column in numeric_columns:

        if data[column].isnull().any():

            data[column] = data[column].fillna(
                data[column].median()
            )

    # Remove duplicates
    data = data.drop_duplicates()

    # Remove remaining missing values
    data = data.dropna()

    rows_after = len(data)

    output_box.delete("1.0", tk.END)

    output_box.insert(
        tk.END,
        "DATA CLEANING COMPLETE\n\n",
        "heading"
    )

    output_box.insert(
        tk.END,
        f"Rows Before Cleaning     : {rows_before}\n"
        f"Missing Values Before    : {missing_before}\n"
        f"Duplicate Rows Removed   : {duplicates}\n"
        f"Rows After Cleaning      : {rows_after}\n\n"
    )

    output_box.insert(
        tk.END,
        "Dataset is ready for analysis.",
        "highlight"
    )

    update_column_lists()

    status_label.config(
        text="● Dataset cleaned successfully"
    )

    messagebox.showinfo(
        "Cleaning Complete",
        "Your dataset has been cleaned successfully."
    )


# ============================================================
# SHOW COLUMNS
# ============================================================

def show_columns():

    if not check_data():
        return

    output_box.delete("1.0", tk.END)

    output_box.insert(
        tk.END,
        "DATASET COLUMNS\n\n",
        "heading"
    )

    for index, column in enumerate(
        data.columns,
        start=1
    ):

        output_box.insert(
            tk.END,
            f"  {index:02d}  {column}\n"
        )


# ============================================================
# SHOW DATA TYPES
# ============================================================

def show_data_types():

    if not check_data():
        return

    output_box.delete("1.0", tk.END)

    output_box.insert(
        tk.END,
        "COLUMN DATA TYPES\n\n",
        "heading"
    )

    output_box.insert(
        tk.END,
        data.dtypes.to_string()
    )


# ============================================================
# SAVE DATA
# ============================================================

def save_data():

    if not check_data():
        return

    filename = filedialog.asksaveasfilename(
        title="Save Cleaned Dataset",
        defaultextension=".csv",
        filetypes=[
            ("CSV Files", "*.csv")
        ],
        initialfile="cleaned_data.csv"
    )

    if not filename:
        return

    try:

        data.to_csv(
            filename,
            index=False
        )

        status_label.config(
            text="● Dataset saved successfully"
        )

        messagebox.showinfo(
            "Success",
            "Dataset saved successfully!"
        )

    except Exception as e:

        messagebox.showerror(
            "Save Error",
            str(e)
        )


# ============================================================
# UPDATE GRAPH COLUMNS
# ============================================================

def update_column_lists():

    if data is None:
        return

    columns = list(data.columns)

    x_column["values"] = columns
    y_column["values"] = columns

    if columns:

        x_column.current(0)

        if len(columns) > 1:
            y_column.current(1)
        else:
            y_column.current(0)


# ============================================================
# GET GRAPH COLUMNS
# ============================================================

def get_columns():

    if not check_data():
        return None, None

    x = x_column.get()
    y = y_column.get()

    if not x or not y:

        messagebox.showwarning(
            "Column Selection Required",
            "Please select both X and Y columns."
        )

        return None, None

    return x, y


# ============================================================
# BAR GRAPH
# ============================================================

def bar_graph():

    x, y = get_columns()

    if x is None:
        return

    try:

        chart_data = data[[x, y]].dropna()

        plt.figure(figsize=(9, 5))

        plt.bar(
            chart_data[x].astype(str),
            pd.to_numeric(
                chart_data[y],
                errors="coerce"
            )
        )

        plt.xlabel(x)
        plt.ylabel(y)
        plt.title(f"{y} by {x}")

        plt.xticks(rotation=45)

        plt.tight_layout()
        plt.show()

    except Exception as e:

        messagebox.showerror(
            "Chart Error",
            f"Unable to create bar chart.\n\n{e}"
        )


# ============================================================
# LINE GRAPH
# ============================================================

def line_graph():

    x, y = get_columns()

    if x is None:
        return

    try:

        chart_data = data[[x, y]].dropna()

        plt.figure(figsize=(9, 5))

        plt.plot(
            chart_data[x],
            pd.to_numeric(
                chart_data[y],
                errors="coerce"
            ),
            marker="o"
        )

        plt.xlabel(x)
        plt.ylabel(y)
        plt.title(f"{y} Trend by {x}")

        plt.xticks(rotation=45)

        plt.grid(True, alpha=0.3)

        plt.tight_layout()
        plt.show()

    except Exception as e:

        messagebox.showerror(
            "Chart Error",
            f"Unable to create line chart.\n\n{e}"
        )


# ============================================================
# SCATTER PLOT
# ============================================================

def scatter_graph():

    x, y = get_columns()

    if x is None:
        return

    try:

        x_data = pd.to_numeric(
            data[x],
            errors="coerce"
        )

        y_data = pd.to_numeric(
            data[y],
            errors="coerce"
        )

        chart_data = pd.DataFrame({
            x: x_data,
            y: y_data
        }).dropna()

        if chart_data.empty:

            messagebox.showwarning(
                "Invalid Data",
                "Scatter plots require numeric X and Y columns."
            )

            return

        plt.figure(figsize=(9, 5))

        plt.scatter(
            chart_data[x],
            chart_data[y]
        )

        plt.xlabel(x)
        plt.ylabel(y)
        plt.title(f"{y} vs {x}")

        plt.grid(True, alpha=0.3)

        plt.tight_layout()
        plt.show()

    except Exception as e:

        messagebox.showerror(
            "Chart Error",
            str(e)
        )


# ============================================================
# HISTOGRAM
# ============================================================

def histogram():

    if not check_data():
        return

    column = y_column.get()

    if not column:

        messagebox.showwarning(
            "Column Required",
            "Please select a numeric Y column."
        )

        return

    numeric_data = pd.to_numeric(
        data[column],
        errors="coerce"
    ).dropna()

    if numeric_data.empty:

        messagebox.showwarning(
            "Invalid Column",
            "Please select a numeric column."
        )

        return

    plt.figure(figsize=(9, 5))

    plt.hist(
        numeric_data,
        bins=10,
        edgecolor="white"
    )

    plt.xlabel(column)
    plt.ylabel("Frequency")
    plt.title(f"Distribution of {column}")

    plt.tight_layout()
    plt.show()


# ============================================================
# PIE CHART
# ============================================================

def pie_chart():

    if not check_data():
        return

    column = x_column.get()

    if not column:

        messagebox.showwarning(
            "Column Required",
            "Please select an X column."
        )

        return

    counts = data[column].dropna().value_counts().head(10)

    if counts.empty:

        messagebox.showwarning(
            "No Data",
            "No valid data available for the pie chart."
        )

        return

    plt.figure(figsize=(8, 7))

    plt.pie(
        counts.values,
        labels=counts.index.astype(str),
        autopct="%1.1f%%"
    )

    plt.title(f"Distribution of {column}")

    plt.tight_layout()
    plt.show()


# ============================================================
# CLEAR OUTPUT
# ============================================================

def clear_output():

    output_box.delete(
        "1.0",
        tk.END
    )


# ============================================================
# EXIT
# ============================================================

def exit_program():

    answer = messagebox.askyesno(
        "Exit Application",
        "Are you sure you want to exit?"
    )

    if answer:
        root.destroy()


# ============================================================
# MAIN APPLICATION WINDOW
# ============================================================

root = tk.Tk()

root.title("Data Detective Agent | Professional Analytics")

root.geometry("1100x780")

root.minsize(900, 650)

root.configure(bg=BG_COLOR)


# ============================================================
# TTK STYLE
# ============================================================

style = ttk.Style()

style.theme_use("clam")

style.configure(
    "TCombobox",
    fieldbackground=CARD_COLOR,
    background=CARD_COLOR,
    foreground=TEXT_COLOR,
    arrowcolor=TEXT_COLOR,
    padding=7
)

style.configure(
    "TLabelframe",
    background=BG_COLOR,
    foreground=TEXT_COLOR
)

style.configure(
    "TLabelframe.Label",
    background=BG_COLOR,
    foreground=ACCENT_COLOR,
    font=("Arial", 11, "bold")
)


# ============================================================
# HEADER
# ============================================================

header_frame = tk.Frame(
    root,
    bg=HEADER_COLOR,
    height=90
)

header_frame.pack(
    fill="x"
)

header_frame.pack_propagate(False)


tk.Label(
    header_frame,
    text="DATA DETECTIVE",
    font=("Arial", 24, "bold"),
    bg=HEADER_COLOR,
    fg=TEXT_COLOR
).pack(
    pady=(15, 0)
)


tk.Label(
    header_frame,
    text="Professional CSV Analysis & Visualization Platform",
    font=("Arial", 10),
    bg=HEADER_COLOR,
    fg=MUTED_TEXT
).pack()


# ============================================================
# MAIN CONTAINER
# ============================================================

main_frame = tk.Frame(
    root,
    bg=BG_COLOR
)

main_frame.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=15
)


# ============================================================
# FILE SECTION
# ============================================================

file_frame = ttk.LabelFrame(
    main_frame,
    text=" DATASET MANAGEMENT "
)

file_frame.pack(
    fill="x",
    pady=(0, 12)
)


tk.Label(
    file_frame,
    text="Select Dataset:",
    bg=BG_COLOR,
    fg=TEXT_COLOR,
    font=("Arial", 10, "bold")
).grid(
    row=0,
    column=0,
    padx=12,
    pady=12
)


file_choice = ttk.Combobox(
    file_frame,
    values=[
        "data.csv",
        "messy.csv"
    ],
    state="readonly",
    width=22
)

file_choice.grid(
    row=0,
    column=1,
    padx=8,
    pady=12
)

file_choice.current(0)


tk.Button(
    file_frame,
    text="LOAD DATASET",
    command=load_file,
    bg=ACCENT_COLOR,
    fg="#000000",
    font=("Arial", 9, "bold"),
    relief="flat",
    padx=12,
    pady=7
).grid(
    row=0,
    column=2,
    padx=8
)


tk.Button(
    file_frame,
    text="UPLOAD CSV",
    command=upload_file,
    bg=SUCCESS_COLOR,
    fg="#FFFFFF",
    font=("Arial", 9, "bold"),
    relief="flat",
    padx=12,
    pady=7
).grid(
    row=0,
    column=3,
    padx=8
)


# ============================================================
# ANALYSIS SECTION
# ============================================================

analysis_frame = ttk.LabelFrame(
    main_frame,
    text=" DATA ANALYSIS TOOLS "
)

analysis_frame.pack(
    fill="x",
    pady=12
)


analysis_buttons = [
    ("DATA PREVIEW", show_data),
    ("MISSING VALUES", show_missing),
    ("DATASET INFO", count_rows),
    ("CLEAN DATA", clean_data),
    ("COLUMNS", show_columns),
    ("DATA TYPES", show_data_types),
    ("SAVE DATA", save_data),
    ("CLEAR", clear_output)
]


for index, (text, command) in enumerate(
    analysis_buttons
):

    tk.Button(
        analysis_frame,
        text=text,
        command=command,
        width=17,
        bg=CARD_COLOR,
        fg=TEXT_COLOR,
        activebackground=ACCENT_COLOR,
        activeforeground="#000000",
        font=("Arial", 9, "bold"),
        relief="flat",
        pady=8
    ).grid(
        row=index // 4,
        column=index % 4,
        padx=8,
        pady=8
    )


# ============================================================
# GRAPH SECTION
# ============================================================

graph_frame = ttk.LabelFrame(
    main_frame,
    text=" DATA VISUALIZATION "
)

graph_frame.pack(
    fill="x",
    pady=12
)


tk.Label(
    graph_frame,
    text="X Axis:",
    bg=BG_COLOR,
    fg=TEXT_COLOR,
    font=("Arial", 10, "bold")
).grid(
    row=0,
    column=0,
    padx=(12, 5),
    pady=12
)


x_column = ttk.Combobox(
    graph_frame,
    state="readonly",
    width=18
)

x_column.grid(
    row=0,
    column=1,
    padx=5,
    pady=12
)


tk.Label(
    graph_frame,
    text="Y Axis:",
    bg=BG_COLOR,
    fg=TEXT_COLOR,
    font=("Arial", 10, "bold")
).grid(
    row=0,
    column=2,
    padx=(15, 5),
    pady=12
)


y_column = ttk.Combobox(
    graph_frame,
    state="readonly",
    width=18
)

y_column.grid(
    row=0,
    column=3,
    padx=5,
    pady=12
)


graph_buttons = [
    ("BAR CHART", bar_graph),
    ("LINE CHART", line_graph),
    ("SCATTER PLOT", scatter_graph),
    ("HISTOGRAM", histogram),
    ("PIE CHART", pie_chart)
]


for index, (text, command) in enumerate(
    graph_buttons
):

    tk.Button(
        graph_frame,
        text=text,
        command=command,
        width=16,
        bg=ACCENT_COLOR,
        fg="#000000",
        activebackground=SUCCESS_COLOR,
        font=("Arial", 9, "bold"),
        relief="flat",
        pady=7
    ).grid(
        row=1,
        column=index,
        padx=6,
        pady=(0, 12)
    )


# ============================================================
# OUTPUT SECTION
# ============================================================

output_label = tk.Label(
    main_frame,
    text="ANALYSIS OUTPUT",
    bg=BG_COLOR,
    fg=ACCENT_COLOR,
    font=("Arial", 11, "bold")
)

output_label.pack(
    anchor="w",
    pady=(10, 5)
)


output_frame = tk.Frame(
    main_frame,
    bg=CARD_COLOR
)

output_frame.pack(
    fill="both",
    expand=True
)


scrollbar = tk.Scrollbar(
    output_frame
)

scrollbar.pack(
    side=tk.RIGHT,
    fill=tk.Y
)


output_box = tk.Text(
    output_frame,
    bg=OUTPUT_COLOR,
    fg=TEXT_COLOR,
    insertbackground=TEXT_COLOR,
    font=("Consolas", 10),
    relief="flat",
    padx=15,
    pady=15,
    yscrollcommand=scrollbar.set
)

output_box.pack(
    side=tk.LEFT,
    fill="both",
    expand=True
)


output_box.tag_config(
    "heading",
    font=("Arial", 14, "bold"),
    foreground=ACCENT_COLOR
)

output_box.tag_config(
    "subheading",
    font=("Arial", 11, "bold"),
    foreground=SUCCESS_COLOR
)

output_box.tag_config(
    "highlight",
    foreground=SUCCESS_COLOR,
    font=("Arial", 10, "bold")
)


scrollbar.config(
    command=output_box.yview
)


# ============================================================
# STATUS BAR
# ============================================================

status_label = tk.Label(
    root,
    text="  ● Ready | Load or upload a CSV dataset to begin",
    bg=HEADER_COLOR,
    fg=MUTED_TEXT,
    anchor="w",
    font=("Arial", 9)
)

status_label.pack(
    fill=tk.X,
    side=tk.BOTTOM,
    ipady=7
)


# ============================================================
# START APPLICATION
# ============================================================

root.mainloop()