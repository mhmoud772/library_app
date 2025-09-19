from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from . import db
from .models import Member

members_bp = Blueprint("members", __name__, template_folder="templates")


@members_bp.route("/")
@login_required
def list_members():
    members = Member.query.all()
    return render_template("members/list.html", members=members)


@members_bp.route("/add", methods=["GET", "POST"])
@login_required
def add_member():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]

        new_member = Member(name=name, email=email, phone=phone)
        db.session.add(new_member)
        db.session.commit()
        flash("تمت إضافة العضو بنجاح.")
        return redirect(url_for("members.list_members"))

    return render_template("members/add.html")
