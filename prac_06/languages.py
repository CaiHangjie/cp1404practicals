"""
CP1404 Practical 06 - Programming language class.
Estimate:40min
Start time:19:01
Actual:24mins
"""

from programming_language import  ProgrammingLanguage

def main():
    """Display language details and list the dynamically typed languages."""
    python = ProgrammingLanguage("Python", "Dynamic",True, 1991)
    ruby = ProgrammingLanguage("Ruby", "Dynamic", True, 1995)
    visual_basic = ProgrammingLanguage("Visual Basic", "Static",False, 1991)
    print(python)

    language = [python, ruby, visual_basic]

    print("The dynamically typed languages are:")
    for language in language:
        if language.is_dynamic():
            print(language.name)



main()