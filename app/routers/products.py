from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import require_role
from app.models.employee import Employee
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse


router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

# Create product
@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(
    product_data: ProductCreate,
    db: Session = Depends(get_db),
    current_employee: Employee = Depends(require_role("Admin"))
):
    existing_product = db.scalar(
        select(Product).where(
            Product.product_name == product_data.product_name,
            Product.company_id == current_employee.company_id
        )
    )

    if existing_product:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Product already exists"
        )

    new_product = Product(
        product_name=product_data.product_name,
        description=product_data.description,
        company_id=current_employee.company_id
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product

# Get all products
@router.get("/", response_model=list[ProductResponse])
def get_products(
    db: Session = Depends(get_db),
    current_employee: Employee = Depends(require_role("Admin"))
):
    products = db.scalars(
        select(Product).where(
            Product.company_id == current_employee.company_id
        )
    ).all()

    return products

# Get product by ID
@router.get("/{product_id}", response_model=ProductResponse)
def get_product_by_id(
    product_id: int,
    db: Session = Depends(get_db),
    current_employee: Employee = Depends(require_role("Admin"))
):
    product = db.scalar(
        select(Product).where(
            Product.id == product_id,
            Product.company_id == current_employee.company_id
        )
    )

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    return product

# Update product
@router.put("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    product_data: ProductUpdate,
    db: Session = Depends(get_db),
    current_employee: Employee = Depends(require_role("Admin"))
):
    product = db.scalar(
        select(Product).where(
            Product.id == product_id,
            Product.company_id == current_employee.company_id
        )
    )

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    existing_product = db.scalar(
        select(Product).where(
            Product.product_name == product_data.product_name,
            Product.company_id == current_employee.company_id,
            Product.id != product_id
        )
    )

    if existing_product:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Product name already exists"
        )

    product.product_name = product_data.product_name
    product.description = product_data.description

    db.commit()
    db.refresh(product)

    return product


# Deactivate product
@router.patch("/{product_id}/deactivate", response_model=ProductResponse)
def deactivate_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_employee: Employee = Depends(require_role("Admin"))
):
    product = db.scalar(
        select(Product).where(
            Product.id == product_id,
            Product.company_id == current_employee.company_id
        )
    )

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    product.is_active = False

    db.commit()
    db.refresh(product)

    return product