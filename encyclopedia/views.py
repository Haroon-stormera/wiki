from django.shortcuts import render
from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect
from django.urls import reverse
from django import forms
import random
import markdown2
from . import util

def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request, title):
    content = util.get_entry(title)
    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": "The requested page was not found."
        })
    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "content": markdown2.markdown(content),
    })

def create(request):
    return render(request, "encyclopedia/create.html")

def random_page(request):
    entries = util.list_entries()
    random_entry = random.choice(entries)
    return HttpResponseRedirect(reverse("entry", args=[random_entry]))

def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request, title):
    content = util.get_entry(title)
    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": "The requested page was not found."
        })
    else:
        html_content = markdown2.markdown(content)
        return render(request, "encyclopedia/entry.html", {
            "title": title,
            "content": html_content,
        })


def search(request):
    query = request.GET.get("q")
    if query:
        entries = util.list_entries()
        #  Exact match
        if query in entries:
            return redirect("entry", title=query)
        #  Partial matches
        results = [entry for entry in entries if query.lower() in entry.lower()]
        return render(request, "encyclopedia/search.html", {
            "results": results,
            "query": query
        })
    return redirect("index")
class NewPageForm(forms.Form):
    title = forms.CharField(label="Page Title")
    content = forms.CharField(widget=forms.Textarea, label="Page Content")

def create(request):
    if request.method == "POST":
        form = NewPageForm(request.POST)
        if form.is_valid():
            title = form.cleaned_data["title"]
            content = form.cleaned_data["content"]

            # If page already exists
            if util.get_entry(title):
                return render(request, "encyclopedia/error.html", {
                    "message": "This page already exists."
                })

            # Save new page
            util.save_entry(title, content)
            return redirect("entry", title=title)

    else:
        form = NewPageForm()

    return render(request, "encyclopedia/create.html", {
        "form": form
    })
class EditPageForm(forms.Form):
    content = forms.CharField(widget=forms.Textarea, label="Page Content")

def edit(request, title):
    content = util.get_entry(title)
    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": "Page not found."
        })

    if request.method == "POST":
        form = EditPageForm(request.POST)
        if form.is_valid():
            new_content = form.cleaned_data["content"]
            util.save_entry(title, new_content)
            return redirect("entry", title=title)

    else:
        form = EditPageForm(initial={"content": content})

    return render(request, "encyclopedia/edit.html", {
        "title": title,
        "form": form
    })
def random_page(request):
    entries = util.list_entries()
    random_title = random.choice(entries)  # pick a random one
    return redirect("entry", title=random_title)
