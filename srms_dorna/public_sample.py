"""Isolated training sample: no identities, enrollment, uploads, or certificates."""
from django.shortcuts import render
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods

QUESTIONS = (
    {
        "key":"q1", "prompt":"A caller asks for a student's address. What is the first step?",
        "options":(("a","Read it from the record"),("b","Verify identity and check the sharing policy"),("c","Forward the entire record")),
        "correct":"b", "explanation":"Verify identity and authorization before disclosing any personal information."
    },
    {
        "key":"q2","prompt":"You receive a spreadsheet with unnecessary student details. What should you do?",
        "options":(("a","Save a personal copy"),("b","Share it in the department group"),("c","Use only the required fields through the approved system")),
        "correct":"c","explanation":"Data minimization reduces unnecessary exposure; use approved systems and access controls."
    },
    {
        "key":"q3","prompt":"You suspect a record was sent to the wrong person. What is the appropriate response?",
        "options":(("a","Report it promptly through the approved incident process"),("b","Wait to see if anyone notices"),("c","Delete the message and take no other action")),
        "correct":"a","explanation":"Prompt reporting enables the responsible team to investigate and contain a possible incident."
    },
)

@never_cache
@require_http_methods(["GET","POST"])
def training_sample(request):
    """Grade fixed, fictional training questions without accessing application models."""
    context = {"questions": QUESTIONS, "total": len(QUESTIONS)}
    status = 200
    if request.method == "POST":
        choices = {}
        for question in QUESTIONS:
            values = request.POST.getlist(question["key"])
            allowed = {key for key, _ in question["options"]}
            if len(values) != 1 or values[0] not in allowed:
                context["error"] = "Choose one answer for every question."
                status = 400
                break
            choices[question["key"]] = values[0]
        if status == 200:
            results = [{"correct": choices[q["key"]] == q["correct"], "prompt": q["prompt"], "explanation": q["explanation"]} for q in QUESTIONS]
            score = sum(result["correct"] for result in results)
            context.update(results=results, score=score, passed=score / len(QUESTIONS) >= 0.70)
    return render(request, "public_sample.html", context, status=status)
