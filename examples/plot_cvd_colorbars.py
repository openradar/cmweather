"""
===================================
Choose a CVD Colormap for your Plot
===================================

This is an example of some of the CVD friendly colormaps in cmweather,
and how to add them to your own plots.

"""

print(__doc__)

# Author: Max Grover and Zach Sherman
# License: BSD 3 clause

import matplotlib.pyplot as plt
import numpy as np

import cmweather  # noqa

######################################
# **Plot the available colormaps**
#
# Let's see which CVD colormaps are available directly from cmweather!
# We use a helper function from matplotlib to plot this.

# Setup some helper functions and ranges to visualize our colormaps, from matplotlib
gradient = np.linspace(0, 1, 256)
gradient = np.vstack((gradient, gradient))


def plot_color_gradients(cmap_category, cmap_list):
    # One readable swatch per colormap. The category title sits above the bars
    # so it does not collide with the first swatch.
    nrows = len(cmap_list)
    fig, axs = plt.subplots(
        nrows=nrows,
        figsize=(7.2, 0.55 * nrows + 0.8),
        squeeze=False,
        layout='constrained',
    )
    fig.suptitle(cmap_category, fontsize=13)

    for ax, cmap_name in zip(axs.ravel(), cmap_list):
        ax.imshow(gradient, aspect='auto', cmap=cmap_name)
        ax.set_axis_off()
        ax.text(
            -0.02,
            0.5,
            cmap_name,
            va='center',
            ha='right',
            fontsize=11,
            transform=ax.transAxes,
            clip_on=False,
        )


######################################
# **Color Vision Deficiency (CVD) Friendly Colormaps**
#
# We recommend starting with these CVD friendly colormaps.
# These colormaps are the most inclusive, and should be used where
# possible.

#######################################
# **Reflectivity Colormaps**
#
# These CVD colormaps were created for equivalent reflectivity factor.

plot_color_gradients(
    r'CVD-Friendly $Z_{e}$ Colormaps',
    ['LangRainbow12', 'HomeyerRainbow', 'ChaseSpectral', 'SpectralExtended'],
)

########################################
# **Velocity Colormaps**
#
# These CVD colormaps were created for mean Doppler velocity.

plot_color_gradients('CVD-Friendly Velocity Colormaps', ['balance', 'twilight_shifted'])

########################################
# **Polarization Colormaps**
#
# These CVD colormaps were created for polarization moments such as
# differential reflectivity and depolarization ratio.

plot_color_gradients('CVD-Friendly Polarization Colormaps', ['CM_depol', 'plasmidis'])
