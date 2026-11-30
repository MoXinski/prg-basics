def open_file(file_name):
    with open(file_name, 'r') as file:
        return file.read()

def email_sender(file_name):
    content = open_file(file_name).splitlines()
    for line in content:
        if 'From' in line:
            a = line.find('<')
            b = line.find('>')
            email = line[a+1:b]
    return email

def email_recipient(file_name):
    content = open_file(file_name).splitlines()
    for line in content:
        if 'To' in line:
            a = line.find('<')
            b = line.find('>')
            email = line[a+1:b]
    return email

def email_subject(file_name):
    content = open_file(file_name).splitlines()
    for line in content:
        if 'Subject' in line:
            a = line.find(':')
            email = line[a+2:]
    return email

def email_body(file_name):
    content = open_file(file_name).splitlines()
    i=0
    for line in content:
        if 'Content-Transfer-Encoding' in line:
            a = i+1
        i+=1
    ans=''
    for line in content[a:]:
        ans += line+'\n'
    return ans
    