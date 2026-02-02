from simple_salesforce import Salesforce

sf = Salesforce(
    username = '<YOUR_USERNAME>',
    password = '<YOUR_PASSWORD>',
    security_token = '<YOUR_SECURITY_TOKEN>'
)

lead_data = {
    'FirstName': 'Test',
    'LastName': 'Lead',
    'Email': 'testlead@example.com',
    'Phone': '111-111-1111',
    'LeadSource' : 'Test',
    'Source_Extra_Data_Long__c' : 'Test'
}

if __name__ == '__main__':
    print(f'Posting lead data to APEX /leads/ endpoint: {lead_data}')
    try:
        result = sf.apexecute('leads/', method='POST', data = lead_data)
        print(f'Response: {result}')
    except Exception as ex:
        print(f'Error calling APEX endpoint: {ex}')
