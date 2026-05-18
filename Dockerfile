FROM public.ecr.aws/sam/build-python3.10:latest

WORKDIR /app

COPY requirements.txt .

RUN pip install --upgrade pip && \
    pip install -r requirements.txt

COPY . .