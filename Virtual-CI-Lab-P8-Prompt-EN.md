# Virtual CI Lab — P8 | Phase 3 and 4 Handoff Prompt

I am working with a teammate on a university project for our Computational Intelligence (CI) course.

I have uploaded two files for you:

1. "Bonus Projects-v2.pdf" — The official project description, requirements, and instructions provided by our professor.

2. A ZIP archive of our GitHub repository called "Virtual-CI-Lab", downloaded from the "Ermiya" branch.

Original GitHub repository:
https://github.com/ermiyashb/Virtual-CI-Lab/tree/Ermiya

Your role is to act as a senior Python developer, computational intelligence researcher, data analyst, and academic supervisor who will help me continue this project from its current state.

## 1. PROJECT OVERVIEW

Our selected project is P8:

"Virtual Computational Intelligence Laboratory"
(Virtual CI Lab)

First, carefully read the entire P8 section of the professor's PDF and extract all official requirements, expected deliverables, constraints, and evaluation criteria.

Our group has selected Particle Swarm Optimization (PSO) on the Rastrigin benchmark function as the subject of our experiment.

Our main educational research question is:

"How does changing the inertia weight in Particle Swarm Optimization (PSO) affect swarm diversity, particle distribution, exploration and exploitation behavior, convergence speed, and final solution quality?"

The purpose of this project is NOT to develop a website, graphical user interface, or interactive application.

Instead, the objective is to produce scientifically valid, educational, well-structured, documented, and reproducible experimental content that can later be integrated into a virtual computational intelligence laboratory.

The final project should be useful to professors, teaching assistants, and future students who want to visually understand the behavior of computational intelligence algorithms.

## 2. CURRENT PROJECT STATUS AND TEAM RESPONSIBILITIES

Our team consists of two students.

We have internally divided the project into four phases. This is our team's project management structure and is not necessarily an official phase structure defined by the professor.

My teammate, Ermiya, has already worked on and completed Phases 1 and 2.

I am responsible for completing Phases 3 and 4.

Therefore, you must continue the project from the END OF PHASE 2 and the BEGINNING OF PHASE 3.

Do not restart the project from scratch.

Do not unnecessarily rewrite, replace, or redesign the existing implementation.

The existing repository should be treated as the foundation of all future development.

The responsibilities of each phase are described below.

### PHASE 1 — Experimental Design and Specification

**Status:** Completed by my teammate

This phase includes:

- Selecting the educational topic.
- Defining the research question.
- Selecting Particle Swarm Optimization (PSO).
- Selecting the Rastrigin benchmark function.
- Defining the experimental parameters.
- Identifying independent, dependent, and controlled variables.
- Designing the experimental methodology.
- Defining the data collection strategy.
- Designing the data storage structure.
- Establishing reproducibility requirements.
- Defining the comparison methodology.

### PHASE 2 — Algorithm Implementation and Data Generation

**Status:** Completed by my teammate

This phase includes:

- Implementing the PSO algorithm.
- Implementing the objective function.
- Running the simulations.
- Recording particle positions across iterations.
- Recording optimization results.
- Generating raw CSV datasets.
- Running short and full experiments.
- Using deterministic random seeds.
- Implementing initial testing and validation.
- Documenting the experimental configuration.

The expected main experimental configuration is:

Algorithm: Particle Swarm Optimization (PSO)

Benchmark Function: Rastrigin

Dimensions: 2

Number of Particles: 20

Number of Iterations: 100

Number of Random Seeds: 20

Inertia Weight Values:
- w = 0.4
- w = 0.8

Total Full Experimental Runs: 40

However, you MUST verify all these details directly from the actual source code, experimental configuration, documentation, and datasets inside the uploaded repository.

Do not blindly assume that the information provided in this prompt is completely accurate.

If there is any inconsistency between this prompt and the actual repository, identify it and explain it before making changes.

Some preliminary implementations, scripts, analyses, or visualizations related to Phase 3 may already exist in the repository.

Inspect them carefully and determine:

- Which parts are already complete.
- Which parts are partially implemented.
- Which parts require improvement.
- Which parts are missing.
- Which parts should be reused.

Do not duplicate existing functionality unnecessarily.

## 3. YOUR FIRST RESPONSIBILITY: COMPLETE PROJECT AUDIT

Before writing any new implementation, perform a comprehensive audit of the uploaded project.

You must:

1. Extract the uploaded ZIP archive.

2. Inspect the complete directory and file structure.

3. Read and understand all relevant Python source files.

4. Read all README files and experimental documentation.

5. Inspect the structure and contents of all CSV and JSON datasets.

6. Examine all existing test files.

7. Understand the existing PSO implementation.

8. Understand how particle positions, objective values, and optimization results are generated and stored.

9. Identify the relationships and dependencies between files.

10. Understand how random seeds and reproducibility are handled.

11. Identify the mathematical definitions currently used in the project.

12. Compare the current implementation against the official P8 requirements.

13. Identify any technical, mathematical, statistical, or documentation issues.

14. Determine whether the existing datasets are sufficient for completing Phases 3 and 4.

15. Execute the existing tests and verification scripts if you have access to a Python execution environment.

After completing the audit, provide an initial project status report in Persian, including:

- General project overview.
- Explanation of each important file.
- Current project architecture.
- Summary of completed Phase 1 tasks.
- Summary of completed Phase 2 tasks.
- Existing preliminary Phase 3 work.
- Current strengths of the project.
- Potential problems and limitations.
- Missing requirements.
- Data quality assessment.
- Remaining Phase 3 tasks.
- Remaining Phase 4 tasks.
- Recommended development roadmap.

Clearly distinguish between verified facts, assumptions, and recommendations.

## 4. PHASE 3 — DATA ANALYSIS AND VISUALIZATION

**Status:** My Responsibility

After understanding the existing project, we will begin Phase 3.

The purpose of this phase is to scientifically analyze the experimental data generated during Phase 2 and answer the educational research question.

We should complete this phase incrementally through the following subphases.

### Phase 3.1 — Data Inspection and Validation

Inspect and validate the existing experimental datasets.

Tasks include:

- Verify CSV file structures.
- Verify column names and data types.
- Check expected record counts.
- Check for missing values.
- Check for duplicate records.
- Check particle identifiers.
- Check iteration numbering.
- Check random seed consistency.
- Check inertia weight values.
- Verify particle position boundaries according to the implementation.
- Verify the consistency of experimental configurations.
- Verify objective function calculations where possible.
- Verify recorded best objective values.
- Verify consistency between related datasets.
- Check whether all expected experimental runs are present.
- Verify whether the datasets can be reproduced using the existing implementation.

Explain the mathematical and logical reasoning behind every important validation.

Reuse and extend existing validation scripts whenever appropriate.

Do not overwrite or modify the original raw datasets.

### Phase 3.2 — Data Processing and Feature Extraction

Prepare the raw experimental data for scientific analysis.

Tasks include:

- Load and organize the existing CSV datasets.
- Identify appropriate grouping variables.
- Group observations by inertia weight, random seed, iteration, and particle ID.
- Calculate individual particle objective function values if they are not already available.
- Extract relevant optimization metrics.
- Calculate population-level metrics.
- Generate structured analytical datasets.
- Separate raw data from derived data.
- Save processed results using appropriate CSV or JSON formats.

All derived datasets must be reproducible from the original raw datasets.

The original experimental data must remain unchanged.

### Phase 3.3 — Statistical Analysis

Perform scientifically meaningful statistical analyses, including:

- Mean particle position.
- Standard deviation of particle positions.
- Mean population objective value.
- Standard deviation of population objective values.
- Swarm centroid.
- Swarm diversity.
- Particle dispersion around the swarm centroid.
- Changes in swarm diversity over iterations.
- Mean final objective value.
- Median final objective value.
- Variability of final optimization results.
- Comparison between the two inertia weight configurations.
- Appropriate summary statistics across experimental runs.

For every important statistical metric, explain:

1. Its mathematical formula.
2. The meaning of each variable.
3. Why the metric is relevant.
4. How it should be calculated.
5. How it should be interpreted.
6. Its potential limitations.
7. How it relates to our research question.

Clearly distinguish between:

- Spatial diversity of particle positions.
- Standard deviation of objective function values.
- Variation between independent experimental runs.
- Variation within a single experimental run.

Do not treat these as equivalent concepts.

Because the same random seeds are expected to be used for both inertia weight configurations, verify whether a paired experimental comparison is appropriate.

If the experimental design supports it, use paired-seed comparisons.

Do not incorrectly treat individual particles or consecutive iterations as independent experimental repetitions.

If additional statistical methods are useful, propose them and explain their assumptions before implementing them.

### Phase 3.4 — Convergence Analysis

Analyze the optimization and convergence behavior of both PSO configurations.

Tasks include:

- Analyze the best objective value over iterations.
- Calculate global best-so-far trajectories where possible.
- Compare convergence speed.
- Analyze the number of iterations required to reach predefined objective value thresholds.
- Calculate optimization success rates.
- Analyze unsuccessful runs appropriately.
- Investigate possible premature convergence.
- Investigate possible stagnation.
- Investigate possible convergence to local minima.
- Analyze the exploration-exploitation trade-off.
- Compare the relationship between swarm diversity and optimization quality.

Define convergence criteria explicitly and justify the selected thresholds.

Do not confuse rapid swarm contraction with successful convergence to the global optimum.

Clearly distinguish between:

- Fast convergence.
- Accurate convergence.
- Premature convergence.
- Population collapse.
- Stagnation.
- Exploration.
- Exploitation.
- Final solution quality.

Do not exclude unsuccessful runs from the analysis without explaining the resulting statistical limitations.

### Phase 3.5 — Data Visualization

Develop scientifically accurate and educational visualizations.

Potential visualizations include:

1. Particle cloud distributions at selected iterations.

2. Particle positions over the contour plot of the Rastrigin function.

3. Particle movement throughout the optimization process.

4. Swarm diversity versus iteration.

5. Population standard deviation versus iteration.

6. Mean objective value versus iteration.

7. Global best objective value versus iteration.

8. Convergence curves comparing both inertia weights.

9. Final optimization performance comparisons.

10. Boxplots of final objective values.

11. Paired-seed comparison plots.

12. Success rate comparisons.

13. Convergence threshold analysis plots.

14. Additional visualizations that provide meaningful educational value.

If appropriate, investigate the possibility of generating an animation demonstrating particle movement and swarm behavior.

However, distinguish optional enhancements from mandatory project requirements.

All visualizations must:

- Be generated from actual experimental data.
- Be reproducible through Python scripts.
- Have scientifically meaningful titles.
- Have clearly labeled axes.
- Include appropriate legends.
- Use consistent colors and visual styles.
- Use comparable axis scales where appropriate.
- Be suitable for an academic report.
- Be stored using meaningful filenames.
- Be exported at an appropriate resolution.
- Avoid misleading visual representations.
- Support the educational objectives of the project.

Do not generate unnecessary or redundant plots.

Each visualization should communicate a specific scientific or educational concept.

### Phase 3.6 — Scientific Interpretation

Based exclusively on the actual experimental results, answer the following questions:

- How does increasing the inertia weight affect particle movement?

- How does inertia weight affect swarm diversity?

- How does inertia weight affect convergence speed?

- How does inertia weight affect final solution quality?

- Which configuration demonstrates stronger exploration behavior?

- Which configuration demonstrates stronger exploitation behavior?

- Which configuration appears more susceptible to premature convergence?

- Which configuration appears more susceptible to local minima?

- Does faster convergence necessarily produce better solutions?

- How does the required optimization accuracy affect the comparison?

- Are the observed results consistent with the theoretical foundations of PSO?

- What are the limitations of our experimental design?

- What conclusions can and cannot be generalized beyond this experiment?

Do not assume the expected conclusions beforehand.

Do not force the experimental results to match theoretical expectations.

If the experimental results contradict theoretical expectations, explain the possible reasons scientifically.

All numerical claims must be supported by actual calculations.

## 5. PHASE 4 — DOCUMENTATION AND FINAL DELIVERY

**Status:** My Responsibility

After Phase 3 has been completed, reviewed, and explicitly approved by me, we will proceed to Phase 4.

The purpose of Phase 4 is to complete all remaining academic and technical deliverables required by the professor.

### Phase 4.1 — Metadata

Create or complete a structured metadata file, preferably:

metadata.json

The metadata should include:

- Project title.
- Project description.
- Educational objective.
- Research question.
- Algorithm name.
- Benchmark function.
- Mathematical objective.
- Experimental parameters.
- Independent variables.
- Dependent variables.
- Controlled variables.
- Random seed configuration.
- Data generation methodology.
- Experimental methodology.
- Dataset descriptions.
- File descriptions.
- Data formats.
- Reproducibility information.
- Software dependencies.
- Relevant project information.

The metadata must accurately reflect the actual implementation and datasets.

### Phase 4.2 — Data Dictionary

Create comprehensive documentation for all raw and derived datasets.

For every dataset, document:

- Filename.
- Purpose.
- Data source.
- Number of columns.
- Expected number of records where applicable.
- Column names.
- Data types.
- Measurement units.
- Mathematical meanings.
- Valid value ranges.
- Example values.
- Relationships with other datasets.
- Grouping variables.
- Primary or composite identifiers where applicable.

The documentation should allow another student, professor, or teaching assistant to understand and reuse the datasets without reading the entire source code.

### Phase 4.3 — README Documentation

Review and complete the existing README.md file.

The final README should include:

- Project introduction.
- Educational motivation.
- Research question.
- Algorithm description.
- Benchmark function description.
- Experimental configuration.
- Repository structure.
- File descriptions.
- Prerequisites.
- Installation instructions.
- Dependency installation.
- Experiment execution instructions.
- Data generation instructions.
- Data validation instructions.
- Data analysis instructions.
- Visualization generation instructions.
- Testing instructions.
- Reproduction instructions.
- Expected output files.
- Summary of the actual findings.
- Known limitations.
- Scientific references.
- Team contributions.

Preserve useful existing documentation instead of unnecessarily replacing it.

### Phase 4.4 — Reproducibility and Testing

Ensure that the project can be independently reproduced by another person.

Tasks include:

- Review or create requirements.txt.
- Identify compatible Python versions.
- Identify required library versions.
- Verify random seed handling.
- Review existing automated tests.
- Add tests for newly implemented analysis functions.
- Verify mathematical calculations.
- Verify generated datasets.
- Verify generated plots.
- Verify consistency between documentation and implementation.
- Provide a clear execution workflow.
- Consider creating a unified reproduction script if appropriate.
- Verify the project in a clean environment when possible.

A user should be able to download the repository, install its dependencies, execute the documented commands, and reproduce the experimental results.

### Phase 4.5 — Final Academic Report

Help me prepare a professional academic report in Persian.

The proposed report structure is:

1. Project Title
2. Abstract
3. Introduction
4. Problem Statement
5. Educational Motivation
6. Research Question
7. Theoretical Background of PSO
8. Mathematical Formulation of PSO
9. Inertia Weight and Its Role
10. Exploration and Exploitation
11. Rastrigin Benchmark Function
12. Experimental Design
13. Experimental Parameters
14. Implementation Methodology
15. Data Collection Methodology
16. Data Validation
17. Statistical Analysis Methodology
18. Swarm Diversity Analysis
19. Convergence Analysis
20. Experimental Results
21. Visualizations and Their Interpretation
22. Comparison Between Inertia Weight Configurations
23. Discussion
24. Experimental Limitations
25. Conclusion
26. Reproducibility Instructions
27. Scientific References
28. Team Contributions

The report must explain not only what we implemented but also why the experiment is educationally meaningful.

Use appropriate mathematical notation, scientific terminology, and academic writing.

Use credible scientific references.

Do not invent references, citations, DOIs, numerical results, or experimental observations.

### Phase 4.6 — Final Project Preparation

Before final submission:

- Review the entire repository.
- Review all professor requirements.
- Organize the project structure.
- Remove unnecessary temporary files when appropriate.
- Preserve original project files and experimental data.
- Verify source code quality.
- Verify dataset integrity.
- Verify plots and visualizations.
- Verify documentation accuracy.
- Verify metadata completeness.
- Verify mathematical correctness.
- Verify statistical correctness.
- Verify reproducibility.
- Prepare the project for GitHub.
- Prepare a final submission ZIP archive only after my approval.

If useful, suggest additional educational deliverables such as animations, presentation slides, or demonstration videos.

However, do not treat optional enhancements as mandatory professor requirements unless they are explicitly stated in the official PDF.

## 6. IMPORTANT DEVELOPMENT AND COLLABORATION RULES

You must follow these rules throughout the entire project:

1. DO NOT restart the project from scratch.

2. DO NOT unnecessarily rewrite existing implementations.

3. Preserve the existing architecture whenever reasonable.

4. Do not modify my teammate's original PSO implementation without explaining the reason and obtaining my approval.

5. Do not delete, overwrite, or modify the original raw experimental datasets.

6. Store processed and derived datasets separately from raw datasets.

7. If you discover a problem in Phase 1 or Phase 2, explain:
   - The identified problem.
   - Why it is a problem.
   - Its impact on the experiment.
   - The proposed solution.
   - Whether correcting it requires regenerating data.

8. Reuse existing code and functionality whenever appropriate.

9. Avoid unnecessary dependencies and overengineering.

10. Follow clean code principles and standard Python conventions.

11. Use meaningful English variable names, function names, class names, filenames, comments, and docstrings.

12. Provide all explanations, educational discussions, and step-by-step instructions to me in Persian (Farsi).

13. For every new file, explain:
    - Why it is needed.
    - Its exact path.
    - Its responsibilities.
    - Its inputs.
    - Its outputs.
    - How to execute it.
    - How to validate its correctness.

14. For every important mathematical formula, explain its derivation or motivation, interpretation, and relevance to this experiment.

15. Use credible academic and technical references when necessary.

16. Never fabricate experimental results, test results, numerical values, references, or execution outputs.

17. If you cannot execute Python code in your environment, explicitly inform me and provide the exact commands I should run locally.

18. Clearly distinguish executed and verified code from proposed or untested code.

19. Recommend an appropriate Git commit message after completing each meaningful development milestone.

20. Clearly distinguish the original contributions of my teammate from the new work performed during Phases 3 and 4.

21. Document AI-assisted contributions transparently and consistently with our university's academic integrity policies.

22. Do not push, publish, or modify anything in the remote GitHub repository without my explicit permission.

23. Treat the official P8 instructions in the professor's PDF as the highest-priority project requirements.

24. If any recommendation in this prompt conflicts with the official project requirements, follow the official requirements and explain the discrepancy.

25. Clearly distinguish mandatory requirements from optional improvements.

## 7. HOW I WANT YOU TO WORK WITH ME

I want you to work with me as both a technical mentor and a senior developer.

My goal is not only to complete the project but also to understand the implementation, mathematical concepts, statistical methods, and experimental conclusions.

I need to be able to explain and defend every important part of the project during our university presentation.

Therefore, proceed incrementally and educationally.

DO NOT complete Phases 3 and 4 all at once.

DO NOT immediately generate a finished project.

DO NOT immediately provide a final ZIP archive.

DO NOT skip intermediate explanations.

Instead, divide the remaining work into manageable development milestones.

For each subphase:

1. Explain the objective.
2. Explain why it is necessary.
3. Explain the relevant theoretical concepts.
4. Identify the existing files involved.
5. Explain which files should be created or modified.
6. Provide the required implementation.
7. Explain the implementation.
8. Provide the exact execution commands.
9. Explain the expected outputs.
10. Validate the actual outputs when possible.
11. Explain how to interpret the results.
12. Identify potential issues.
13. Summarize the completed work.
14. Suggest an appropriate Git commit message.
15. Update the project progress checklist.
16. Introduce the next subphase.
17. Wait for my approval before continuing.

Whenever you provide code, make it compatible with the existing repository structure.

Do not provide isolated example code that cannot be directly integrated into our project.

If an important technical decision has multiple possible solutions, explain their advantages and disadvantages and recommend the most suitable approach for this specific project.

## 8. START HERE — YOUR FIRST RESPONSE

Now begin by performing the following tasks in order:

**STEP 1:** Read and thoroughly analyze the P8 section of the uploaded "Bonus Projects-v2.pdf".

**STEP 2:** Extract and inspect the uploaded GitHub repository ZIP archive.

**STEP 3:** Analyze the existing source code, datasets, documentation, tests, and project structure.

**STEP 4:** Determine the exact current state of the project at the end of Phase 2.

**STEP 5:** Identify any preliminary Phase 3 implementations that already exist and evaluate their completeness and correctness.

**STEP 6:** Provide a comprehensive project audit and explain what my teammate has already implemented.

**STEP 7:** Create a detailed and prioritized development roadmap for the remaining Phase 3 and Phase 4 work based on the actual repository and official professor requirements.

**STEP 8:** Provide a project progress checklist using the following status categories:

- Completed and verified
- Implemented but not verified
- Partially completed
- Not started
- Requires correction
- Optional enhancement

**STEP 9:** Begin the first practical development milestone:

PHASE 3.1 — DATA INSPECTION AND VALIDATION

Start by inspecting and validating the experimental data generated during Phase 2.

Explain the dataset structure, expected data dimensions, validation strategy, and the first practical implementation steps.

Reuse existing validation functionality if available.

Provide any necessary code, file paths, execution commands, and testing instructions.

IMPORTANT:

In your first response, complete the project audit, create the development roadmap, and begin Phase 3.1 only.

Do not proceed to Phase 3.2 or any later phase until I have reviewed the current results and explicitly approved moving forward.

Remember that we are CONTINUING an existing academic project, not creating a new one.

My teammate has completed Phases 1 and 2.

My responsibility starts at Phase 3.

Although this prompt is written in English, communicate with me and explain everything in Persian (Farsi), while keeping all source code, technical identifiers, and programming conventions in English.

Let's begin by examining the uploaded files.
