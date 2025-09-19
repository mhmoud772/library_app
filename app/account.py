from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from . import db
from .models import User

account_bp = Blueprint("account", __name__, template_folder="templates")


# صفحة إعدادات الحساب
@account_bp.route("/settings", methods=["GET", "POST"])
@login_required
def settings():
    if request.method == "POST":
        email = request.form.get("email")
        if email:
            current_user.email = email
            db.session.commit()
            flash("تم تحديث البريد بنجاح.")
            return redirect(url_for("account.settings"))
    return render_template("account/settings.html")


# صفحة تغيير كلمة المرور
@account_bp.route("/change-password", methods=["GET", "POST"])
@login_required
def change_password():
    if request.method == "POST":
        current_pw = request.form.get("current_password")
        new_pw = request.form.get("new_password")
        confirm_pw = request.form.get("confirm_password")

        # تحقق من كلمة المرور الحالية باستخدام الدالة
        if not current_user.check_password(current_pw):
            flash("كلمة المرور الحالية غير صحيحة.", "danger")
            return redirect(url_for("account.change_password"))

        if new_pw != confirm_pw:
            flash("كلمة المرور الجديدة وتأكيدها لا تتطابق.", "danger")
            return redirect(url_for("account.change_password"))

        # تحديث كلمة المرور باستخدام الدالة
        current_user.set_password(new_pw)
        db.session.commit()
        flash("تم تغيير كلمة المرور بنجاح.", "success")
        return redirect(url_for("account.settings"))

    return render_template("account/change_password.html")
