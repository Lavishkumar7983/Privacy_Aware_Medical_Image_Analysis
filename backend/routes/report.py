from flask import Blueprint
from flask import jsonify
from flask import send_file

import os

from models.report import Report

report_bp = Blueprint(
    "report",
    __name__,
    url_prefix="/api/report"
)


@report_bp.route("/all", methods=["GET"])
def get_all_reports():

    reports = Report.get_all()

    return jsonify(reports)


@report_bp.route("/details/<filename>", methods=["GET"])
def report_details(filename):

    reports = Report.get_all()

    for report in reports:

        pdf_name = os.path.basename(
            report["pdf_path"]
        )

        if pdf_name == filename:

            return jsonify(report)

    return jsonify({
        "message": "Report not found"
    }), 404


@report_bp.route(
    "/download/<filename>",
    methods=["GET"]
)
def download_report(filename):

    pdf_path = os.path.join(
        "reports",
        filename
    )

    if not os.path.exists(pdf_path):

        return jsonify({
            "message": "File not found"
        }), 404

    return send_file(
        pdf_path,
        as_attachment=True
    )