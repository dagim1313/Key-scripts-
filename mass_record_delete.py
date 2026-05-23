from redcap import Project

api_url = ""
api_token = ""


project = Project(api_url, api_token)
records_to_delete = [
    'record_id_1','record_id_2','record_id_3'
]



project.delete_records(records_to_delete)