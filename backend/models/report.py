from models.db import reports

class Report:

    @staticmethod
    def create(data):

        return reports.insert_one(data)

    @staticmethod
    def get_all():

        return list(reports.find())