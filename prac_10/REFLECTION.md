# CP1404 Practical Reflection

(Replace each `...` with your answer.)

## Estimates

Regarding the **estimates** that you did for practical tasks...

### How was your estimate accuracy?

I overestimated both of the class exercises I checked. For `programming_language.py`, I estimated 40 minutes and recorded 28 minutes, so I was 12 minutes over. For `guitar.py`, I estimated 35 minutes and recorded 30 minutes, so I was 5 minutes over.

### How did your estimate accuracy improve or change during the course of the subject?

My estimates got closer to the actual times across these three tasks. I overestimated the ProgrammingLanguage exercise by 12 minutes and the Guitar exercise by 5 minutes. For project_management.py, I estimated 20 minutes and spent 22 minutes, so I underestimated it by 2 minutes.

### What did you learn from doing these estimates?

I learned that a previous exercise gives me a useful starting point for the next estimate. If I write another small class, I can look at how long the Guitar class took me. For a larger task like project management, I would estimate reading the file, writing the menu, and testing the program separately.


## Code Reviews

### What have you learned from being reviewed by other people?

I asked Bruce whether my code handled a guitar that was exactly 50 years old. His feedback confirmed that it did. I learned that asking about one specific case makes it easier for a reviewer to check the part I am unsure about.

### What have you learned from doing code reviews of other people?

When I reviewed Adrian’s miles converter, I noticed that changing the input text already triggered the conversion. Reading the Python and KV files together helped me see why the same calculation could run twice after one button press.


Provide proper Markdown links (not bare URLs) to two (2) PRs that show you doing good code reviews for any of the past
pracs.  
For each one, write a short explanation of what was good about your review.

### Good Code Review 1

[Callum’s P05 review – naming the function in `emails.py`, line 33](https://github.com/CallumBenn/cp1404practicals/pull/1#discussion_r4731487486)

### Explanation

I used the example `first.last` becoming `First Last` to show why the name `remove_symbols` only describes part of what the function does. I suggested `format_name` because it helps someone reading the code understand what the function returns without having to open it and read each step.

### Good Code Review 2

[Adrian’s P08 review – updating the conversion in `convert_miles_km.py`, line 30](https://github.com/AdrianTan114/cp1404practicals/pull/4#discussion_r4732069370)

### Explanation

I pointed out that changing the input text on line 29 already triggers `handle_convert()` through the `on_text` event in the KV file. That makes the call on line 30 repeat the same calculation. I suggested removing that call and pressing both Up and Down to check that the displayed result still updates correctly.

## Practicals

### Regarding the **practical tasks** overall, what would you change if you were in charge of the subject?

I would add a short testing checklist to the longer practicals. For the project manager, a checklist could ask us to add a project, save it, close the program and open it again. That would give us a clear way to check that the data was saved correctly.

### What did you do really well for practicals in this subject?

One thing I did well was check my programs one step at a time. For the taxi practical, I checked that an 18 km trip cost $48.80, then started a new fare and checked that 1 km cost $7.00. The second check helped me see that the new trip started fresh.
