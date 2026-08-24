-- GitHub Projects SQL Analysis
-- Task 2 requirements

-- 1. More than 10,000 stars
SELECT name, owner, stars, language
FROM Repositories
WHERE stars > 10000
ORDER BY stars DESC;

-- 2. Repository names containing Machine
SELECT name, owner, stars, language
FROM Repositories
WHERE name LIKE '%Machine%'
   OR name LIKE '%machine%'
ORDER BY stars DESC;

-- 3. AND
SELECT name, owner, stars, language
FROM Repositories
WHERE stars > 100000 AND forks > 20000
ORDER BY stars DESC;

-- 4. OR
SELECT name, owner, stars, language
FROM Repositories
WHERE language = 'Python' OR language = 'TypeScript'
ORDER BY stars DESC;

-- 5. NOT
SELECT name, owner, stars, language
FROM Repositories
WHERE NOT language = 'Python'
ORDER BY stars DESC;

-- 6. Sort by stars
SELECT name, owner, stars
FROM Repositories
ORDER BY stars DESC;

-- 7. Top 10
SELECT name, owner, stars, forks, language
FROM Repositories
ORDER BY stars DESC
LIMIT 10;

-- 8. Total repositories
SELECT COUNT(*) AS total_repositories
FROM Repositories;

-- 9. Average stars
SELECT ROUND(AVG(stars), 2) AS average_stars
FROM Repositories;

-- 10. Languages with more than 5 repositories
SELECT language, COUNT(*) AS repository_count
FROM Repositories
GROUP BY language
HAVING COUNT(*) > 5
ORDER BY repository_count DESC;
