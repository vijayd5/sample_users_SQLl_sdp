from pyspark import pipelines as dp
from pyspark.sql.functions import col

# This file defines a sample transformation.
# Edit the sample below or add new transformations
# using "+ Add" in the file browser.

@dp.table
def sample_users_nov_25_2102():
    return (
        spark.sql("""
            SELECT 
  u.user_id,
  u.name AS guest_name,
  u.country,
  p.title AS property_title,
  b.check_in,
  b.total_amount, email, user_type
FROM samples.wanderbricks.bookings AS b
JOIN samples.wanderbricks.users AS u ON b.user_id = u.user_id
JOIN samples.wanderbricks.properties AS p ON b.property_id = p.property_id
"""   )
    )
