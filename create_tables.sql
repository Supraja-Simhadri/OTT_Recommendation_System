-- Create dim_user
CREATE TABLE dim_user (
    user_id INT PRIMARY KEY,
    user_name VARCHAR(100),
    age INT,
    location VARCHAR(100),
    subscription_type VARCHAR(50)
);

-- Create dim_content
CREATE TABLE dim_content (
    content_id INT PRIMARY KEY,
    title VARCHAR(200),
    genre VARCHAR(50),
    language VARCHAR(50),
    release_year INT,
    platform VARCHAR(100)
);

-- Create fact_views
CREATE TABLE fact_views (
    view_id SERIAL PRIMARY KEY,
    user_id INT REFERENCES dim_user(user_id),
    content_id INT REFERENCES dim_content(content_id),
    view_timestamp TIMESTAMP,
    watch_duration INT,
    rating FLOAT
);
