# AWS Lambda: Monitor Unencrypted S3 Buckets

## Overview

This AWS Lambda function lists all Amazon S3 buckets in your account and checks whether server-side encryption (SSE) is enabled for each bucket. It prints out the names of buckets that do **not** have SSE enabled. This helps improve security posture by identifying unencrypted buckets.

---

## Step-by-Step Process

### 1. Create IAM Role for Lambda

- Go to the AWS IAM console.
- Create a new role for Lambda service.
- Attach the managed policy **AmazonS3ReadOnlyAccess**.
- Name it (e.g., `LambdaS3ReadOnlyRole`).
- Save the role.

### 2. Create Lambda Function

- Open AWS Lambda console.
- Create a new function:
  - Name: `CheckS3Encryption`
  - Runtime: Python 3.x
  - Execution role: Use existing role `LambdaS3ReadOnlyRole`
- Paste the following Python code in the editor:

for i, bucket in enumerate(response['Buckets'], start=1):
    bucket_name = bucket['Name']
    print(f"Checking bucket {i}/{total_buckets}: {bucket_name}")
    try:
        s3.get_bucket_encryption(Bucket=bucket_name)
    except s3.exceptions.ClientError as e:
        error_code = e.response['Error']['Code']
        if error_code == 'ServerSideEncryptionConfigurationNotFoundError':
            unencrypted_buckets.append(bucket_name)
        else:
            print(f"Error checking bucket {bucket_name}: {e}")

if unencrypted_buckets:
    print(f"Buckets without server-side encryption: {unencrypted_buckets}")
else:
    print("All buckets have server-side encryption enabled.")


- Deploy your function.

### 3. Increase Timeout and Memory

- Go to **Configuration → General configuration**.
- Edit and set:
  - Timeout: 1 minute (or higher as needed)
  - Memory: 512 MB (recommended for faster execution)
- Save changes.

### 4. Test the Lambda Function

- In the Lambda console, click **Test**.
- Create a new test event named `manual_test`.
- Use an empty JSON `{}` as event input.
- Save and click **Test** to run.
- Check the execution result and the CloudWatch logs.
- Confirm output shows either all buckets encrypted or lists unencrypted buckets.

---

## GitHub Submission Steps

1. Sign in to [GitHub](https://github.com).
2. Create a new repository (e.g., `aws-lambda-s3-encryption-check`).
3. Upload these files:
   - `lambda_check_s3_encryption.py` — Your Lambda Python code file.
   - `README.md` — This documentation file.
   - Screenshots folder (optional) containing:
     - Lambda code in AWS console
     - Test event setup
     - CloudWatch logs output
     - S3 bucket encryption settings (console)
4. Use the GitHub web interface or Git CLI:
   - Git CLI example:
     ```
     git init
     git add lambda_check_s3_encryption.py README.md screenshots/
     git commit -m "Add Lambda S3 encryption check code and documentation"
     git branch -M main
     git remote add origin https://github.com/yourusername/aws-lambda-s3-encryption-check.git
     git push -u origin main
     ```
5. After upload, copy the GitHub repo URL and submit as required.

---

## Summary

This project automates scanning of S3 buckets for encryption enforcement using AWS Lambda and Python (Boto3). It enforces security standards proactively and generates logs for audit and corrective action.

---

## Screenshots

_Add screenshots here detailing:_

- Lambda function code editor.
- Test event creation UI.
- Successful Lambda execution logs.
- S3 bucket encryption configuration for validation.

---

For any clarifications or help with Git commands, feel free to ask.
