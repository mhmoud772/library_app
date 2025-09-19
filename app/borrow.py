from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from datetime import datetime
from . import db
from .models import BorrowedBook, Book, Member

borrow_bp = Blueprint("borrow", __name__, template_folder="templates")


@borrow_bp.route("/")
@login_required
def list_borrows():
    borrows = BorrowedBook.query.all()
    return render_template("borrow/list.html", borrows=borrows)


@borrow_bp.route("/add", methods=["GET", "POST"])
@login_required
def add_borrow():
    books = Book.query.filter(Book.available > 0).all()
    members = Member.query.all()

    if request.method == "POST":
        book_id = request.form["book_id"]
        member_id = request.form["member_id"]
        return_date = request.form["return_date"]

        borrow = BorrowedBook(
            book_id=book_id,
            member_id=member_id,
            return_date=datetime.strptime(return_date, "%Y-%m-%d"),
        )

        book = Book.query.get(book_id)
        book.available -= 1

        db.session.add(borrow)
        db.session.commit()
        flash("تم تسجيل الاستعارة بنجاح.")
        return redirect(url_for("borrow.list_borrows"))

    return render_template("borrow/add.html", books=books, members=members)
