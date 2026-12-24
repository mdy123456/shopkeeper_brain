# util/minio_utils.py

import io
import json
import logging

from minio import Minio

from config.minio_config import minio_config

logger = logging.getLogger(__name__)


def _build_client() -> Minio:
    """创建MinIO客户端，并保证存储桶存在、开放匿名只读策略"""
    client = Minio(
        endpoint=minio_config.endpoint,
        access_key=minio_config.access_key,
        secret_key=minio_config.secret_key,
        # secure=False 是否启用HTTPS加密连接；False=用HTTP，True=用HTTPS；本地/内网部署一律写False
        secure=False,
    )

    # 存储桶不存在则创建
    if not client.bucket_exists(minio_config.bucket_name):
        client.make_bucket(minio_config.bucket_name)

    # 设置存储桶策略为 Public Read（只读权限开放给匿名用户）
    # 这样前端可以直接通过 URL 访问图片，而不需要预签名 URL
    policy = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Principal": {"AWS": ["*"]},
                "Action": ["s3:GetObject"],
                "Resource": [f"arn:aws:s3:::{minio_config.bucket_name}/*"],
            }
        ],
    }
    client.set_bucket_policy(minio_config.bucket_name, json.dumps(policy))

    return client


try:
    minio_client = _build_client()
except Exception as e:
    logger.error(f"Minio init failed: {e}")
    minio_client = None


def get_minio_client() -> Minio | None:
    """获取全局MinIO客户端（初始化失败时返回None）"""
    return minio_client


if __name__ == "__main__":
    # 连接 MinIO -> 校验存储桶 -> 上传/读取/删除一个测试对象
    client = get_minio_client()
    if client is None:
        raise RuntimeError(
            f"MinIO 客户端初始化失败，请检查 MINIO_ENDPOINT：{minio_config.endpoint}"
        )

    print(f"endpoint: {minio_config.endpoint}")
    print(f"bucket: {minio_config.bucket_name}")
    print(f"bucket_exists: {client.bucket_exists(minio_config.bucket_name)}")

    # 上传测试对象
    object_name = "test/hello.txt"
    data = b"hello minio"
    client.put_object(
        bucket_name=minio_config.bucket_name,
        object_name=object_name,
        data=io.BytesIO(data),
        length=len(data),
        content_type="text/plain",
    )
    print(f"上传成功: {object_name}")

    # 读取对象元信息
    stat = client.stat_object(minio_config.bucket_name, object_name)
    print(f"读取成功: size={stat.size}")

    # 生成预签名访问URL
    print(f"预签名URL: {client.presigned_get_object(minio_config.bucket_name, object_name)}")

    # 删除测试对象
    client.remove_object(minio_config.bucket_name, object_name)
    print(f"删除成功: {object_name}")

    print("MinIO 可用")
