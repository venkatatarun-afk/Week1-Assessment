#!/usr/bin/env python
# coding: utf-8

# # Week 1 Assessment - Task 4
# 
# ## City Data Analysis
# 
# This notebook analyzes population and temperature
# data for different Indian cities.

# In[1]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("../data/cities.csv")

print(df)


# In[2]:


print("Dataset information:")
print(df.info())

print("\nStatistical description:")
print(df.describe())

print("\nAverage population:")
print(df["population"].mean())

print("\nAverage temperature:")
print(df["temperature"].mean())

print("\nChennai records:")
print(df[df["city"] == "Chennai"])


# In[3]:


city_population = df.groupby("city")["population"].mean()

print(city_population)

city_population.plot(
    kind="bar",
    color="skyblue",
    title="Average Population by City"
)

plt.xlabel("City")
plt.ylabel("Population")
plt.tight_layout()
plt.show()


# In[4]:


get_ipython().run_line_magic('timeit', 'df["population"].mean()')


# ## 5. Findings
# 
# - Chennai appears twice in the dataset.
# - Delhi has the highest population in the sample.
# - Bangalore has the lowest temperature.
# - Delhi has the highest temperature.
# - The dataset contains six records.
