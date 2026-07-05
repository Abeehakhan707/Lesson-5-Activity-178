import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

df = sns.load_dataset("penguins")

df = df.rename(columns={
    "bill_length_mm": "Culmen Length (mm)",
    "bill_depth_mm": "Culmen Depth (mm)",
    "flipper_length_mm": "Flipper Length (mm)",
    "body_mass_g": "Body Mass (g)"
})

df = df.dropna()

bins = np.arange(30, 62, 2)

plt.figure(figsize=(6,4))
plt.hist(df["Culmen Length (mm)"],
         bins=bins,
         color="blue",
         edgecolor="black")
plt.title("Histogram of Culmen Length")
plt.xlabel("Culmen Length (mm)")
plt.ylabel("Frequency")
plt.grid(alpha=0.3)
plt.show()

bins = np.arange(13, 22.5, 0.5)

plt.figure(figsize=(6,4))
plt.hist(df["Culmen Depth (mm)"],
         bins=bins,
         color="red",
         edgecolor="black")
plt.title("Histogram of Culmen Depth")
plt.xlabel("Culmen Depth (mm)")
plt.ylabel("Frequency")
plt.grid(alpha=0.3)
plt.show()

bins = np.arange(170, 235, 5)

plt.figure(figsize=(6,4))
plt.hist(df["Flipper Length (mm)"],
         bins=bins,
         color="orange",
         edgecolor="black")
plt.title("Histogram of Flipper Length")
plt.xlabel("Flipper Length (mm)")
plt.ylabel("Frequency")
plt.grid(alpha=0.3)
plt.show()

bins = np.arange(2500, 6500, 250)

plt.figure(figsize=(6,4))
plt.hist(df["Body Mass (g)"],
         bins=bins,
         color="violet",
         edgecolor="black")
plt.title("Histogram of Body Mass")
plt.xlabel("Body Mass (g)")
plt.ylabel("Frequency")
plt.grid(alpha=0.3)
plt.show()