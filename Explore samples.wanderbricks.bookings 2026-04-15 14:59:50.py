# Databricks notebook source
from pyspark.sql import functions as F

df = spark.table("samples.wanderbricks.bookings")   # adjust table name
display(df)

# COMMAND ----------

print("Parag")
