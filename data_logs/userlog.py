from data_logs.models  import UserActivityLog

def LogActivity(user, activity, tag_address):
    user =   UserActivityLog()
    user.name = user
    user.activity = activity
    user.tag = tag_address
    user.save()  