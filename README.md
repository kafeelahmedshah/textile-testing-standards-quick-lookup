# Textile Testing Standards Quick Lookup

**AI234 Capstone Project — Roll No. 25TE089**  
Department of Textile Engineering, Mehran University of Engineering and Technology (MUET), Jamshoro.

## Project overview

A Streamlit web application that helps textile engineering students quickly search selected ISO, ASTM and AATCC textile testing standards and view their general purpose.

## Features

- Search by standard number, title, category, material, purpose or keyword
- Filter by standards organization: ISO, ASTM and AATCC
- Filter by textile testing category
- View the selected standard's title, material and purpose
- View a small organization overview chart
- Download the filtered reference data as CSV
- Responsible-use and limitations note

## Project files

```text
25TE089_Textile_Testing_Standards_Quick_Lookup/
├── app.py
├── requirements.txt
└── README.md
```

## Run locally

1. Install Python 3.9 or later.
2. Open a terminal in this project folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the application:

   ```bash
   streamlit run app.py
   ```

5. Open the local URL shown in the terminal (usually `http://localhost:8501`).

## Deploy on Streamlit Community Cloud

1. Create a **public** GitHub repository.
2. Upload `app.py`, `requirements.txt` and `README.md`.
3. Sign in to Streamlit Community Cloud using your GitHub account.
4. Choose **Create app**, select your repository and branch, and set the main file path to `app.py`.
5. Deploy and test the public application URL.

## Important reference-data note

The application contains a small curated educational dataset with concise descriptions of selected standards. It is not an official standards database and does not reproduce full standards. Standard editions, titles, scopes and requirements may be revised. Verify the current edition and full test method directly with the issuing organization before using a standard for coursework, laboratory work, quality control or commercial decisions.

Useful official starting points:

- ISO: https://www.iso.org/standards.html
- ASTM International: https://www.astm.org/
- AATCC: https://www.aatcc.org/

## Responsible AI and limitations

The application is a searchable reference tool; it does not perform physical testing, certify products, or determine compliance. Its summaries may omit important test conditions and exceptions. Users should consult the official published standard and their instructor or laboratory supervisor when interpreting requirements.

## Assignment details

- Course: Artificial Intelligence (AI234)
- Project: Textile Testing Standards Quick Lookup
- Student roll number: 25TE089
- Department: Textile Engineering
- University: MUET, Jamshoro
- Instructor: Dr. Pardeep Kumar Gianchandani
