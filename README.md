# ES 3063 Comprehensive Final

Course materials and study tools for the comprehensive Solid State Electronics final, covering the entire class from crystal structure through the final diode lectures.

## Start here

1. Download [the 172-card flashcard deck](ES3063_Final_Concept_Flashcards.html) and open it in a browser. It works offline, includes five diagrams, and saves your review marks in that browser. Start with the **25-card Past-exam sampler**.
2. Read [the course context and study map](COURSE_CONTEXT.md) to connect the lecture topics, old exam formats, and calculation workflows.
3. Work through [the 16-page comprehensive review](study/ES3063_Comprehensive_Final_Review.pdf). Its 100-point practice final is on pages 10-11, followed by solutions and cumulative drills.
4. Attempt [the 40-problem computational practice packet](study/ES3063_Comprehensive_Final_Computational_Practice.pdf). Questions come before the worked solutions; problems 10, 12, 18, 19, 25, and 36 follow the main calculation styles from Exams 1-3.

The expected format, as described in the original study chats, is roughly half conceptual True/False questions with explanations and half numerical work. Show the model, assumptions, setup, algebra, and units: the professor emphasizes understanding the method.

## Materials

| Folder | Contents |
| --- | --- |
| [materials/lectures](materials/lectures/) | 34 lecture decks, including the uploaded revisions |
| [materials/exams](materials/exams/) | The three previous exam solutions/keys |
| [materials/quizzes](materials/quizzes/) | 9 uploaded quiz files, including the photographed sheet |
| [materials/homework](materials/homework/) | 7 homework and suggested-problem files |
| [materials/reference](materials/reference/) | The uploaded textbook and both formula-sheet copies |
| [materials/other](materials/other/) | The separately uploaded EE4273 topology handout |
| [study](study/) | The comprehensive review, computational packet, and recovered practice source |

All **57 original upload entries** are represented. Original filenames and duplicate uploads are retained. [MATERIALS.md](MATERIALS.md) lists every file and identifies identical copies; [manifest.json](manifest.json) records file sizes and SHA-256 checksums, plus the formula-sheet recovery note. The image named `quiz 9 solution.webp` contains a sheet headed **Quiz 10**; its original filename is preserved.

The working flashcard deck links to the files in this repository. An [unchanged copy of the original deck](study/originals/ES3063_Final_Concept_Flashcards.html) is also included. The computational PDF was rebuilt from the saved problem text and generator from the original practice chat, with the recorded corrections applied and source links updated for this repository.

## Rebuild the computational PDF

Use Python 3.10 or newer:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r study/practice/requirements.txt
python study/practice/build.py
```

The output is `study/ES3063_Comprehensive_Final_Computational_Practice.pdf`. Rebuilding also creates two diagram PNGs beside the source; these are ignored by Git.
