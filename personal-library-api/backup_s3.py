import boto3

def backup_to_s3 ():
    s3 = boto3.client ('s3')
    # library-db-backup
    s3.upload_file ('library.db', 'amzn-s3-fastapi-dashboard-321918867117-us-east-2-an', 'library.db')
    print ("Database backup up to S3")

if __name__ == '__main__':
    backup_to_s3 ()