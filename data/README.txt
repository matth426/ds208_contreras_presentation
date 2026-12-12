README - Survey on Generative AI Use, Learning Confidence, & Academic Performance
==============================================================================
Source: Survey on Generative AI Use, Learning Confidence, & Academic Performance
Collection period: November 6 - 18 (2026)
File: record_data.xlsx (sheet "data")
Rows: 305 respondents | Columns: 19 | Missing values: 0 | Duplicate rows: 0

COLUMN DICTIONARY
id              Respondent ID (1-305, unique)
section         Class section (A-H)
ai_freq         How often generative AI is used for this subject (text)
ai_freq_n       Numeric code of ai_freq
ai_purpose      Main purpose of using generative AI (priority reason), coded:
                  understand      = Understanding concepts and lessons
                  summarize       = Summarizing lessons and learning materials
                  solve           = Solving or explaining problems
                  practice        = Creating practice questions for review
                  complete_tasks  = Generating answers or completing academic tasks
                  no_use          = I do not use generative AI
ai_explain      How often AI is used to explain why an answer/solution works (text)
ai_explain_n    Numeric code of ai_explain
ai_verify       How often AI answers are checked against notes, textbooks, or own calculations (text)
ai_verify_n     Numeric code of ai_verify
try_first       How often the student tries solving a problem alone before asking AI (text)
try_first_n     Numeric code of try_first
conf_concepts   Confident I understand the concepts taught (scale 0-10)
conf_solve      Can solve problems without relying on generative AI (scale 0-10)
conf_assess     Confident I can answer assessment questions on concepts studied (scale 0-10)
attendance      Attendance (%)
class_standing  Class standing score (0-100)
prelim          Prelim exam score (0-100)
midterm         Midterm exam score (0-100)
grade           Grade (numeric, 38-98)

FREQUENCY CODING (the *_n columns)
1 = Never, 2 = Rarely, 3 = Sometimes, 4 = Often, 5 = Very often
(Ordinal scale; treat as ordinal, not strictly interval.)

DATA NOTES
- Several categories are very small: ai_freq "Never" (n=1), ai_purpose "no_use" (n=1)
  and "complete_tasks" (n=3). Consider merging them in analysis.
- prelim and midterm contain scores of 0 (prelim: 2 rows, midterm: 1 row; possible absences/missing exams rather than true zeros).
- Section sizes are uneven (H = 29, A/F = 42).
- Survey responses are self-reported.
