from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from . import db
from .models import Book

books_bp = Blueprint("books", __name__, template_folder="templates")


@books_bp.route("/")
@login_required
def list_books():
    books = Book.query.all()
    return render_template("books/list.html", books=books)


@books_bp.route("/add", methods=["GET", "POST"])
@login_required
def add_book():
    if request.method == "POST":
        title = request.form["title"]
        author = request.form["author"]
        year = request.form["year"]
        isbn = request.form["isbn"]
        quantity = int(request.form["quantity"])

        new_book = Book(
            title=title,
            author=author,
            year=year,
            isbn=isbn,
            quantity=quantity,
            available=quantity,
        )

        db.session.add(new_book)
        db.session.commit()
        flash("تمت إضافة الكتاب بنجاح.")
        return redirect(url_for("books.list_books"))

    return render_template("books/add.html")


@books_bp.route("/edit/<int:book_id>", methods=["GET", "POST"])
@login_required
def edit_book(book_id):
    book = Book.query.get_or_404(book_id)

    if request.method == "POST":
        book.title = request.form["title"]
        book.author = request.form["author"]
        book.year = request.form["year"]
        book.isbn = request.form["isbn"]
        book.quantity = int(request.form["quantity"])
        book.available = int(request.form["quantity"])  # تحديث المتاح إذا لزم الأمر

        db.session.commit()
        flash("تم تعديل بيانات الكتاب بنجاح.")
        return redirect(url_for("books.list_books"))

    return render_template("books/edit.html", book=book)


@books_bp.route("/delete/<int:book_id>", methods=["POST"])
@login_required
def delete_book(book_id):
    book = Book.query.get_or_404(book_id)
    db.session.delete(book)
    db.session.commit()
    flash("تم حذف الكتاب بنجاح.")
    return redirect(url_for("books.list_books"))
