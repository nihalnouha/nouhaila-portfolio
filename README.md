# Nouhaila Elhaou — Portfolio

Personal portfolio of **Nouhaila Elhaou**, Data Engineer (Azure Databricks, Delta Lake, PySpark, Airflow, dbt, Generative AI).

Static site (HTML / CSS / vanilla JS), no build step — deployable as-is on Vercel, Netlify or GitHub Pages.

## Structure

```
index.html      page layout and sections
styles.css      dark / light theme, layout, animations
script.js       content (skills, projects, experience) + interactions
assets/         CV (PDF)
```

To edit content (projects, skills, experience), change the `SKILLS`, `PROJECTS` and `EXPERIENCE` arrays at the top of `script.js`.

## Run locally

```bash
npx http-server . -p 5174
```

## Deploy

Import the repository on [vercel.com/new](https://vercel.com/new) (framework preset: **Other**, no build command). Every push to `main` redeploys automatically.
