import marimo

app = marimo.App()

@app.cell
def cell_email():
    # Email: 23f2005219@ds.study.iitm.ac.in
    pass


@app.cell
def cell_x_values():
    import numpy as np
    # Generate x values from 0 to 10
    my_x = np.linspace(0, 10, 100)
    return my_x


@app.cell
def cell_slider_widget():
    import marimo as mo
    # Create interactive slider
    my_slider = mo.ui.slider(0.1, 5.0, step=0.1, value=1.0, label="Slope (a)")
    return my_slider


@app.cell
def cell_y_calculation(my_x, my_slider):
    # Data dependency: uses x values and slider value
    slope = my_slider.value
    y = slope * my_x
    return y, slope, my_x


@app.cell
def cell_plot_and_markdown(y, slope, my_x):
    import marimo as mo
    # Plot y = a * x using Marimo’s plotting
    plot = mo.ui.plot(
        my_x,
        y,
        title=f"y = {slope:.2f} * x",
        x_label="x",
        y_label="y"
    )

    # Dynamic markdown report
    report = mo.md(f"""
    ## Analysis Report

    With `a = {slope:.2f}`,
    the resulting variable relationship is `y = a * x`.

    *Move the slider to see changes in the chart and output below!*
    """)

    return plot, report
