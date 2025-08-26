# OTT Recommendation System

## Domain: Media

### Goal
Build a recommendation engine to suggest OTT content to users based on viewing patterns and preferences using collaborative filtering.

### Pipeline
Logs → Spark MLlib ALS → Hive/PostgreSQL → Snowflake

### Technologies Used
- Spark MLlib
- Hive / PostgreSQL
- Snowflake

### Data Modeling

#### fact_views
- user_id
- content_id
- view_timestamp
- watch_duration
- rating

#### dim_user
- user_id
- user_name
- age
- location
- subscription_type

#### dim_content
- content_id
- title
- genre
- language
- release_year
- platform
