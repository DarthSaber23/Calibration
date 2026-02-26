# Linear Calibration Tool

A desktop GUI application for performing linear least-squares curve fitting. Enter a set of (x, y) data points, click **Fit Curve**, and the app computes the best-fit line using `scipy.optimize.curve_fit`, displays the equation in the form **y = m \* x + b**, and renders a graph of the data and the fitted line side by side.

---

## Project Information

| Field             | Details                        |
|-------------------|--------------------------------|
| **Project Name**  | Linear Calibration Tool        |
| **Description**   | GUI-based linear least-squares curve fitting tool using `scipy.optimize.curve_fit` |
| **Category**      | Instrumentation / IoT Calibration Utility |
| **Created By**    | Radityo Fajar — IoT Squad      |
| **Initial Release** | v1.0.0                       |
| **Last Version**  | v1.0.0                         |
| **Last Updated**  | 26 February 2026               |
| **Language**      | Python 3.8+                    |
| **Platform**      | Windows / Linux / macOS        |
| **License**       | Internal Use                   |

---

## Version History

| Version | Date              | Author                      | Description                              |
|---------|-------------------|-----------------------------|------------------------------------------|
| v1.0.0  | 26 February 2026  | Radityo Fajar — IoT Squad   | Initial release: tkinter GUI, `scipy` linear curve fit, embedded matplotlib graph, data point management (add / remove / clear), result display as `y = m * x + b` |

---

## Prerequisites

- **Python 3.8 or higher** — [Download Python](https://www.python.org/downloads/)
- **pip** (bundled with Python)

---

## Installation

1. Download or clone this project folder to your machine.

2. Open a terminal (Command Prompt, PowerShell, or bash) and navigate to the project folder:

   ```bash
   cd path/to/Calibration
   ```

3. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```

---

## Running the App

```bash
python calibration_app.py
```

The GUI window will open immediately.

---

## Usage Guide

### Step 1 — Enter a data point
Type a numeric value into the **x** field and a numeric value into the **y** field at the top of the left panel.

### Step 2 — Add the point
Click **Add Point**. The pair will appear in the data list below as `(x, y)`.  
Repeat steps 1–2 for every data point you want to include.

### Step 3 — Manage the list (optional)
- To delete one entry: click on it in the list to highlight it, then click **Remove Selected**.
- To start over: click **Clear All**.

### Step 4 — Fit the curve
Click **Fit Curve**. The app runs `scipy.optimize.curve_fit` with a linear model on your data.

### Step 5 — Read the result
The fitted equation is shown in the **Result** section at the bottom of the left panel:

```
y = m * x + b
```

where **m** is the gradient (slope) and **b** is the offset (bias/intercept), both rounded to 6 decimal places.

### Step 6 — Inspect the graph
The right panel updates with:
- **Blue dots** — your input data points (scatter plot)
- **Red line** — the least-squares fitted line extrapolated across the x range
- Grid, axis labels, and a legend are included for readability

---

## Example

| x   | y    |
|-----|------|
| 1.0 | 2.1  |
| 2.0 | 3.9  |
| 3.0 | 6.2  |
| 4.0 | 8.0  |
| 5.0 | 10.1 |

Expected result (approximate): `y = 2.010000 * x + 0.040000`

---

## Dependencies

| Library      | Purpose                                      |
|--------------|----------------------------------------------|
| `numpy`      | Array handling and numerical operations       |
| `scipy`      | `curve_fit` for least-squares optimization   |
| `matplotlib` | Plotting the scatter graph and fitted line   |
| `tkinter`    | GUI framework (built-in with Python)         |

---

## Project Structure

```
Calibration/
├── calibration_app.py   # Main application
├── requirements.txt     # Python dependencies
└── README.md            # This file
```
