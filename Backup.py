
import json
import requests # type: ignore #pip install requests
import os
import csv
import re
import pandas as pd 
from datetime import date




redcap_url = ''
api_dictionary = {  
                    #for security reason we have Api are canceled
                }




# This function will export raw CSV
def csv_data_raw(file_paths):
    count = 0

    print(f'\nCSV Raw Data Started!\n')
    with requests.Session() as session:
        for token, file_path in file_paths.items():
            #The base name of a path is the last component of the path
            file_name = os.path.basename(file_path)
            file_path = os.path.join(file_path, 'CSV Data Raw')
            if not os.path.exists(file_path):
                os.makedirs(file_path)

            file_path = os.path.join(file_path, file_name)[:215] + '.csv'

            data = {
                'token': token,
                'content': 'record',
                'action': 'export',
                'format': 'csv',
                'type': 'flat',
                'csvDelimiter': '',
                'rawOrLabel': 'raw',
                'rawOrLabelHeaders': 'raw',
                'exportCheckboxLabel': 'false',
                'exportSurveyFields': 'false',
                'exportDataAccessGroups': 'false', 
                
                'returnFormat': 'json'
            }
            csv_data = session.post(redcap_url,data=data)

            if csv_data.status_code == 200:   
                with open(file_path, mode='wb') as file:
                    file.write(csv_data.content)
                    count += 1
                print(f'{file_name}         Saved!')
            else:
                print(f'CSV Data Raw : {count} files Saved! \n But Something Wrong with Loading {file_name}')
                
    print(f'CSV Data Raw: {count} files saved successfully')
    return count


# This function will export Labeled CSV
def csv_data_label(file_paths):
    count = 0
    print(f'\nCSV Labeled Data Started!\n')
    with requests.Session() as session:
        for token, file_path in file_paths.items():
            #The base name of a path is the last component of the path
            file_name = os.path.basename(file_path)
            file_path = os.path.join(file_path, 'CSV Data Label')
            if not os.path.exists(file_path):
                os.makedirs(file_path)

            file_path = os.path.join(file_path, file_name)[:215] + '.csv'

            data = {
                'token': token,
                'content': 'record',
                'action': 'export',
                'format': 'csv',
                'type': 'flat',
                'csvDelimiter': '',
                'rawOrLabel': 'label',
                'rawOrLabelHeaders': 'raw',
                'exportCheckboxLabel': 'false',
                'exportSurveyFields': 'false',
                'exportDataAccessGroups': 'false', 
                'returnFormat': 'json'
            }
            csv_data = session.post(redcap_url,data=data)

            if csv_data.status_code == 200:   
                with open(file_path, mode='wb') as file:
                    file.write(csv_data.content)
                    count += 1
                print(f'{file_name}         Saved!')

            else:
                print(f'CSV Data Label: {count} files Saved! \n But Something Wrong with Loading {file_name}')
                
    print(f'CSV Data Label: {count} files saved successfully')
    return count

# This function will export Data Dictionary
def csv_data_dictionary(file_paths):
    count = 0
    print(f'\nCSV Data Dictionary Started!\n')
    with requests.Session() as session:
        for token, file_path in file_paths.items():
            #The base name of a path is the last component of the path
            file_name = os.path.basename(file_path)
            file_path = os.path.join(file_path, 'CSV Data Dictionary')
            if not os.path.exists(file_path):
                os.makedirs(file_path)

            file_path = os.path.join(file_path, file_name)[:215] + '.csv'

            data = {
                'token': token,
                'content': 'metadata',
                'format': 'csv',
                'returnFormat': 'csv'
            }
            csv_data = session.post(redcap_url,data=data)

            if csv_data.status_code == 200:   
                with open(file_path, mode='wb') as file:
                    file.write(csv_data.content)
                    count += 1
                print(f'{file_name}         Saved!')

            else:
                print(f'CSV Data Dictionary: {count} files Saved! \n But Something Wrong with Loading {file_name}')
                
    print(f'CSV Data Dictionary: {count} files saved successfully')
    return count

# This function will export Metadata Only
def xml_metadata_only(file_path):
    count = 0
    print(f'\nXML Meta Data Started!\n')
    with requests.Session() as session:
        for token, file_path in file_paths.items():
            #The base name of a path is the last component of the path
            file_name = os.path.basename(file_path)
            file_path = os.path.join(file_path, 'XML Metadata Only')
            if not os.path.exists(file_path):
                os.makedirs(file_path)

            file_path = os.path.join(file_path, file_name)[:215] + '.xml'

            data_config = {'token' : token,
                          'content' : 'project_xml',
                          'format' : 'xml',
                          'returnMetadataOnly' : 'true',
                          'exportFiles' : 'false',
                          'exportSurveyFields' : 'false',
                          'exportDataAccessGroups' : 'false',
                          'returnFormat' : 'json'
                            }
            xml_data = session.post(redcap_url, data = data_config)

            # write xml to local storage
            if xml_data.status_code == 200:
                with open(file_path, mode = 'wb') as file:
                    file.write(xml_data.content)
                    count += 1
                print(f'{file_name}         Saved!')

            else:
                print(f'XML Metadata Only: {count} files Saved! \n But Something Wrong with Loading {file_name}')
                
    print(f'XML Metadata Only: {count} files saved successfully')
    return count

# This function will export Metadata and Data
def xml_metadata_and_data(file_path):
    count = 0
    print(f'\nXML Meta Data with Data Started!\n')
    with requests.Session() as session:
        for token, file_path in file_paths.items():
            #The base name of a path is the last component of the path
            file_name = os.path.basename(file_path)
            file_path = os.path.join(file_path, 'XML Metadata and Data')
            if not os.path.exists(file_path):
                os.makedirs(file_path)

            file_path = os.path.join(file_path, file_name)[:215] + '.xml'

            data_config = {'token' : token,
              'content' : 'project_xml',
              'format' : 'xml',
              'returnMetadataOnly' : 'false',
              'exportFiles' : 'false',
              'exportSurveyFields' : 'false',
              'exportDataAccessGroups' : 'false',
              'returnFormat' : 'json'
                }
            xml_data = session.post(redcap_url, data = data_config)

            # write xml to local storage
            if xml_data.status_code == 200:
                with open(file_path, mode = 'wb') as file:
                    file.write(xml_data.content)
                    count += 1
                print(f'{file_name}         Saved!')

            else:
                print(f'XML Metadata and Data: {count} files Saved! \n But Something Wrong with Loading {file_name}')
                
    print(f'XML Metadata and Data: {count} files saved successfully')
    return count
        

# Summary count of
print(f'Project_Catagory {" "*18} Count \n{"_"*40}')
for key in api_dictionary.keys():
    print(f'{key} : {" "*(35-len(key))} {len(api_dictionary[key])}')

total = sum(len(value) for value in api_dictionary.values())
print(f"Total : {total}")



projects = dict()
#! This code is from redcap Api: export project info
with requests.Session() as session:
    for project_category in api_dictionary.keys():
        project_list = []
        for token in api_dictionary[project_category]: 
            data = {
            'token': token,
            'content': 'project',
            'format': 'json',
            'returnFormat': 'json'
            }
            r =session.post(redcap_url,data = data).json()
            print(r['project_title'])
            project_list.append(r['project_title'])
            projects[project_category]=project_list



current_date = date.today().strftime('%B-%d-%Y')

#root = 'D:\\Backup'+current_date
root = 'C:\\backup'+current_date

sub_root_1 = ''
sub_root_2 = ''
sub_root_3 = ''
file_paths = dict()

if not os.path.exists(root):
    os.makedirs(root)
os.chdir(root)

for folder in projects.keys():
    sub_root_1 = folder
    if not os.path.exists(sub_root_1):
        os.makedirs(sub_root_1)
    for project, token in zip(projects[folder], api_dictionary[folder]): 
        print(project)
        if re.findall(r'[\/:?"<>|]', project):
              project = re.sub(r'[\\/:?"<>|]','_',project)
        # print(project)
        sub_root_2 = sub_root_1 + '\\' + project.strip()
               
        if not os.path.exists(sub_root_2):   #create directory in local computer if it doesn't exist
            os.makedirs(sub_root_2)
        file_paths[token] = sub_root_2    




print('All Folder Created Successfully')

count_csv_raw = csv_data_raw(file_paths)
print(f'Summary [CSV Raw Data]: {count_csv_raw} Total files saved successfully')

count_csv_label = csv_data_label(file_paths)
print(f'Summary [CSV LABELED Data]: {count_csv_label} Total files saved successfully')

count_data_dictionary = csv_data_dictionary(file_paths)
print(f'Summary [Data Dictionary]: {count_data_dictionary} Total files saved successfully')

count_xml_metadata_only = xml_metadata_only(file_paths)
print(f'Summary [Meta Data Only]: {count_xml_metadata_only} Total files saved successfully')

count_xml_metadata_and_data = xml_metadata_and_data(file_paths)
print(f'Summary [Meta Data and Data]: {count_xml_metadata_and_data} Total files saved successfully')
