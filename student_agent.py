"""•	What is Artificial Intelligence?
AI  is an technology that allows computers to think learn and perform tasks like human without any human intervention the only human work is prompting instruction

•	What is an AI agent?
An AI agent is an system which can understand a task, make decision , and perform the actions automatically to achieve an certain goal 

•	What is the difference between a chatbot and an AI agent?
CHATBOT:mainly answers the user questions and comunicate with the users
AGENT:understand the task make decision and take action to complete it goal based agent.

•	What does autonomous decision-making mean?
Autonomous decision making means a system can make its own decision and perform tasks without needing human instuctions at every step."""


def student_agent(question):
    question = question.lower()

    if "timing" in question:
        return "College timing is 9 AM to 4 PM."

    elif "assignment" in question:
        return "Please check your subject assignment deadline."

    elif "placement" in question:
        return "Start preparing aptitude, Python and communication skills."

    elif "exam" in question:
        return "Prepare unit-wise notes and practise previous questions."

    # NEW FEATURE 1: Attendance Information
    elif "attendance" in question:
        return "Please maintain at least 75% attendance."

    # NEW FEATURE 2: Library Information
    elif "library" in question:
        return "College library is open from 9 AM to 5 PM."

    else:
        return "Sorry, I need more information."


print("AI STUDENT ASSISTANT")

while True:
    user_input = input("\nAsk your question: ")

    if user_input.lower() == "exit":
        print("Thank you!")
        break

    response = student_agent(user_input)
    print("Agent:", response)


    """ 
    FEATURE 1:
    this feature enable the key information about the attendance that every student is required to maintain at least 75% attendance in order to be eligible for exams. 

    FEATURE 2
    This feature explains the information about the library "College library is open from 9 AM to 5 PM." so the students know the study hours in using library and can plan their study time accordingly.

MCQ QUESTIONS:
1.B. Work toward a goal by observing, deciding and acting
2.A. Tool
3.B. Retain relevant previous information
4.C. Python
5.A. It can plan and take actions using tools
"""
"""
1. What was the most challenging part of this task?

    The most challenging part was writing the correct conditions to identify student questions and provide suitable answers.

2. What feature would you add next, and why?

    I would add a timetable feature to help students easily check their daily class schedules.

3. What is one real-world problem that could be solved using an AI agent?

    An AI agent can help students by automatically answering college-related questions and providing important academic information.

1. First, I created a function called student_agent() to receive student questions.
2. I converted the questions into lowercase using lower().
3. I used if-elif conditions to check the student's questions.
4. Based on the question, the program gives answers about college timing, assignments, placements and exams.
5. I added an attendance feature to provide attendance information.
6. I added a library feature to provide library timings.
7. I used a while loop to keep the program running until the user types exit.
8. Finally, the program displays the answer using print().

"""

















