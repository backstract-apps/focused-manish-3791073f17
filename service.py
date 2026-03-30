from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_documents(request: Request, db: Session):

    query = db.query(models.Documents)

    documents_all = query.all()
    documents_all = (
        [new_data.to_dict() for new_data in documents_all]
        if documents_all
        else documents_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_all": documents_all},
    }
    return res


async def get_documents_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Documents)
    query = query.filter(and_(models.Documents.id == id))

    documents_one = query.first()

    documents_one = (
        (
            documents_one.to_dict()
            if hasattr(documents_one, "to_dict")
            else vars(documents_one)
        )
        if documents_one
        else documents_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_one": documents_one},
    }
    return res


async def post_documents(
    request: Request,
    db: Session,
    raw_data: schemas.PostDocuments,
):
    tender_id: Union[int, float] = raw_data.tender_id
    document_name: str = raw_data.document_name
    file_url: str = raw_data.file_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "file_url": file_url,
        "tender_id": tender_id,
        "created_at_dt": created_at_dt,
        "document_name": document_name,
    }
    new_documents = models.Documents(**record_to_be_added)
    db.add(new_documents)
    db.commit()
    # db.refresh(new_documents)
    documents_inserted_record = new_documents.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_inserted_record": documents_inserted_record},
    }
    return res


async def put_documents_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDocumentsId,
):
    id: Union[int, float] = raw_data.id
    tender_id: Union[int, float] = raw_data.tender_id
    document_name: str = raw_data.document_name
    file_url: str = raw_data.file_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Documents)
    query = query.filter(and_(models.Documents.id == id))
    documents_edited_record = query.first()

    if documents_edited_record:
        for key, value in {
            "id": id,
            "file_url": file_url,
            "tender_id": tender_id,
            "created_at_dt": created_at_dt,
            "document_name": document_name,
        }.items():
            setattr(documents_edited_record, key, value)

        db.commit()

        # db.refresh(documents_edited_record)

        documents_edited_record = (
            documents_edited_record.to_dict()
            if hasattr(documents_edited_record, "to_dict")
            else vars(documents_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_edited_record": documents_edited_record},
    }
    return res


async def get_applications(request: Request, db: Session):

    query = db.query(models.Applications)

    applications_all = query.all()
    applications_all = (
        [new_data.to_dict() for new_data in applications_all]
        if applications_all
        else applications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_all": applications_all},
    }
    return res


async def get_applications_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Applications)
    query = query.filter(and_(models.Applications.id == id))

    applications_one = query.first()

    applications_one = (
        (
            applications_one.to_dict()
            if hasattr(applications_one, "to_dict")
            else vars(applications_one)
        )
        if applications_one
        else applications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_one": applications_one},
    }
    return res


async def post_applications(
    request: Request,
    db: Session,
    raw_data: schemas.PostApplications,
):
    vendor_id: Union[int, float] = raw_data.vendor_id
    tender_id: Union[int, float] = raw_data.tender_id
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "tender_id": tender_id,
        "vendor_id": vendor_id,
        "created_at_dt": created_at_dt,
    }
    new_applications = models.Applications(**record_to_be_added)
    db.add(new_applications)
    db.commit()
    # db.refresh(new_applications)
    applications_inserted_record = new_applications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_inserted_record": applications_inserted_record},
    }
    return res


async def put_applications_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutApplicationsId,
):
    id: Union[int, float] = raw_data.id
    vendor_id: Union[int, float] = raw_data.vendor_id
    tender_id: Union[int, float] = raw_data.tender_id
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Applications)
    query = query.filter(and_(models.Applications.id == id))
    applications_edited_record = query.first()

    if applications_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "tender_id": tender_id,
            "vendor_id": vendor_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(applications_edited_record, key, value)

        db.commit()

        # db.refresh(applications_edited_record)

        applications_edited_record = (
            applications_edited_record.to_dict()
            if hasattr(applications_edited_record, "to_dict")
            else vars(applications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_edited_record": applications_edited_record},
    }
    return res


async def get_vendor_profiles(request: Request, db: Session):

    query = db.query(models.VendorProfiles)

    vendor_profiles_all = query.all()
    vendor_profiles_all = (
        [new_data.to_dict() for new_data in vendor_profiles_all]
        if vendor_profiles_all
        else vendor_profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendor_profiles_all": vendor_profiles_all},
    }
    return res


async def get_vendor_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.VendorProfiles)
    query = query.filter(and_(models.VendorProfiles.id == id))

    vendor_profiles_one = query.first()

    vendor_profiles_one = (
        (
            vendor_profiles_one.to_dict()
            if hasattr(vendor_profiles_one, "to_dict")
            else vars(vendor_profiles_one)
        )
        if vendor_profiles_one
        else vendor_profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendor_profiles_one": vendor_profiles_one},
    }
    return res


async def post_vendor_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostVendorProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    company_name: str = raw_data.company_name
    gst_number: str = raw_data.gst_number
    verification_status: str = raw_data.verification_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "gst_number": gst_number,
        "company_name": company_name,
        "created_at_dt": created_at_dt,
        "verification_status": verification_status,
    }
    new_vendor_profiles = models.VendorProfiles(**record_to_be_added)
    db.add(new_vendor_profiles)
    db.commit()
    # db.refresh(new_vendor_profiles)
    vendor_profiles_inserted_record = new_vendor_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendor_profiles_inserted_record": vendor_profiles_inserted_record},
    }
    return res


async def put_vendor_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutVendorProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    company_name: str = raw_data.company_name
    gst_number: str = raw_data.gst_number
    verification_status: str = raw_data.verification_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.VendorProfiles)
    query = query.filter(and_(models.VendorProfiles.id == id))
    vendor_profiles_edited_record = query.first()

    if vendor_profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "gst_number": gst_number,
            "company_name": company_name,
            "created_at_dt": created_at_dt,
            "verification_status": verification_status,
        }.items():
            setattr(vendor_profiles_edited_record, key, value)

        db.commit()

        # db.refresh(vendor_profiles_edited_record)

        vendor_profiles_edited_record = (
            vendor_profiles_edited_record.to_dict()
            if hasattr(vendor_profiles_edited_record, "to_dict")
            else vars(vendor_profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendor_profiles_edited_record": vendor_profiles_edited_record},
    }
    return res


async def delete_vendor_profiles_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.VendorProfiles)
    query = query.filter(and_(models.VendorProfiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vendor_profiles_deleted = record_to_delete.to_dict()
    else:
        vendor_profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendor_profiles_deleted": vendor_profiles_deleted},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """JHhwFQbMvbheQUhpGXRxumIPZFS7yo-iaFAw4Yc1JbQ="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_tenders(request: Request, db: Session):

    query = db.query(models.Tenders)

    tenders_all = query.all()
    tenders_all = (
        [new_data.to_dict() for new_data in tenders_all] if tenders_all else tenders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_all": tenders_all},
    }
    return res


async def get_tenders_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tenders)
    query = query.filter(and_(models.Tenders.id == id))

    tenders_one = query.first()

    tenders_one = (
        (
            tenders_one.to_dict()
            if hasattr(tenders_one, "to_dict")
            else vars(tenders_one)
        )
        if tenders_one
        else tenders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_one": tenders_one},
    }
    return res


async def post_tenders(
    request: Request,
    db: Session,
    raw_data: schemas.PostTenders,
):
    tender_id_str: str = raw_data.tender_id_str
    title: str = raw_data.title
    department: str = raw_data.department
    closing_date_dt: str = convert_to_datetime(raw_data.closing_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "department": department,
        "created_at_dt": created_at_dt,
        "tender_id_str": tender_id_str,
        "closing_date_dt": closing_date_dt,
    }
    new_tenders = models.Tenders(**record_to_be_added)
    db.add(new_tenders)
    db.commit()
    # db.refresh(new_tenders)
    tenders_inserted_record = new_tenders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_inserted_record": tenders_inserted_record},
    }
    return res


async def put_tenders_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTendersId,
):
    id: Union[int, float] = raw_data.id
    tender_id_str: str = raw_data.tender_id_str
    title: str = raw_data.title
    department: str = raw_data.department
    closing_date_dt: str = convert_to_datetime(raw_data.closing_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Tenders)
    query = query.filter(and_(models.Tenders.id == id))
    tenders_edited_record = query.first()

    if tenders_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "department": department,
            "created_at_dt": created_at_dt,
            "tender_id_str": tender_id_str,
            "closing_date_dt": closing_date_dt,
        }.items():
            setattr(tenders_edited_record, key, value)

        db.commit()

        # db.refresh(tenders_edited_record)

        tenders_edited_record = (
            tenders_edited_record.to_dict()
            if hasattr(tenders_edited_record, "to_dict")
            else vars(tenders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_edited_record": tenders_edited_record},
    }
    return res


async def delete_tenders_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tenders)
    query = query.filter(and_(models.Tenders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tenders_deleted = record_to_delete.to_dict()
    else:
        tenders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_deleted": tenders_deleted},
    }
    return res


async def delete_documents_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Documents)
    query = query.filter(and_(models.Documents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        documents_deleted = record_to_delete.to_dict()
    else:
        documents_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_deleted": documents_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res


async def delete_applications_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Applications)
    query = query.filter(and_(models.Applications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        applications_deleted = record_to_delete.to_dict()
    else:
        applications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_deleted": applications_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    # define client

    try:
        print(f"callback: {request}")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJzYXVteWEuc2luZ2hAbm92b3N0YWNrLmNvbSIsICJ1c2VyX2lkIjogIjI4Mjk4MDE5MzE5NzRjMmVhMjcxYjFjYzIxNWEyYjY0IiwgIm9yZ19pZCI6ICJOQSIsICJzdGF0ZSI6ICJzaWdudXAiLCAicm9sZV9uYW1lIjogIk5BIiwgInJvbGVfaWQiOiAiTkEiLCAicGxhbl9pZCI6ICIxMDEiLCAiYWNjb3VudF92ZXJpZmllZCI6ICIxIiwgImFjY291bnRfc3RhdHVzIjogIjAiLCAidXNlcl9uYW1lIjogIjI4Mjk4MDE5MzE5NzRjMmVhMjcxYjFjYzIxNWEyYjY0IiwgInNpZ251cF9xdWVzdGlvbiI6IDAsICJ0b2tlbl9saW1pdCI6IG51bGwsICJ0b2tlbl90eXBlIjogImFjY2VzcyIsICJleHAiOiAxNzc1NDY4MzQzLCAiZXhwaXJ5X3RpbWUiOiAxNzc1NDY4MzQzfe_CVhrD6xGAdgwSLtdeIGolFtgrEBvq7cnjueXdRIMCKMvSJ2cg7TrsTv7SZZi2uD6P31L4p3xmDMYosvEJsgo",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "http://local.backstract.io/sigma/api/v1/sso/auth/google/login?collection_id=coll_8418662570bd44f99e7de6f7391acf0c",
                    headers=headers,
                )

            res.raise_for_status()
            print(res.json())

        google_login()
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res
