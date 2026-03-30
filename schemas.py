from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class VendorProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    company_name: Optional[str]=None
    gst_number: Optional[str]=None
    verification_status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadVendorProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    company_name: Optional[str]=None
    gst_number: Optional[str]=None
    verification_status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tenders(BaseModel):
    tender_id_str: Optional[str]=None
    title: Optional[str]=None
    department: Optional[str]=None
    closing_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadTenders(BaseModel):
    tender_id_str: Optional[str]=None
    title: Optional[str]=None
    department: Optional[str]=None
    closing_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Applications(BaseModel):
    vendor_id: Optional[Union[int, float]]=None
    tender_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadApplications(BaseModel):
    vendor_id: Optional[Union[int, float]]=None
    tender_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Documents(BaseModel):
    tender_id: Optional[Union[int, float]]=None
    document_name: Optional[str]=None
    file_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadDocuments(BaseModel):
    tender_id: Optional[Union[int, float]]=None
    document_name: Optional[str]=None
    file_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDocuments(BaseModel):
    tender_id: Optional[Union[int, float]]=None
    document_name: Optional[str]=None
    file_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDocumentsId(BaseModel):
    id: Union[int, float] = Field(...)
    tender_id: Optional[Union[int, float]]=None
    document_name: Optional[str]=None
    file_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostApplications(BaseModel):
    vendor_id: Optional[Union[int, float]]=None
    tender_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutApplicationsId(BaseModel):
    id: Union[int, float] = Field(...)
    vendor_id: Optional[Union[int, float]]=None
    tender_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostVendorProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    company_name: Optional[str]=None
    gst_number: Optional[str]=None
    verification_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutVendorProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    company_name: Optional[str]=None
    gst_number: Optional[str]=None
    verification_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostTenders(BaseModel):
    tender_id_str: Optional[str]=None
    title: Optional[str]=None
    department: Optional[str]=None
    closing_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTendersId(BaseModel):
    id: Union[int, float] = Field(...)
    tender_id_str: Optional[str]=None
    title: Optional[str]=None
    department: Optional[str]=None
    closing_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDocumentsIdQueryParams(BaseModel):
    """Query parameter validation for get_documents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetApplicationsIdQueryParams(BaseModel):
    """Query parameter validation for get_applications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVendorProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_vendor_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVendorProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_vendor_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTendersIdQueryParams(BaseModel):
    """Query parameter validation for get_tenders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTendersIdQueryParams(BaseModel):
    """Query parameter validation for delete_tenders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDocumentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_documents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteApplicationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_applications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
