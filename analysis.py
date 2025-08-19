# /// marimo
# {"marimo_version": "0.14.17"}
# ///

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
    import marimo
    # Create interactive slider (uses top-level marimo import)
    my_slider = marimo.ui.slider(0.1, 5.0, step=0.1, value=1.0, label="Slope (a)")
    return my_slider


@app.cell
def cell_y_calculation(my_x, my_slider):
    slope = my_slider.value
    y = slope * my_x
    return y, slope, my_x


@app.cell
def cell_plot_and_markdown(y, slope, my_x):
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots()
    ax.plot(my_x, y)
    ax.set_title(f"y = {slope:.2f} * x")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    plt.close(fig)

    return {
        "report": marimo.md(f"""
        ## Analysis Report

        With `a = {slope:.2f}`,
        the resulting variable relationship is `y = a * x`.

        *Move the slider to see changes in the chart and output below!*
        """),
        "figure": fig
    }
