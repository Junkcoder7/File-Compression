from pydantic_settings import BaseSettings, SettingsConfigDict

#for filezilla
class FTPSettings(BaseSettings):
    ftp_host : str
    ftp_port : int
    ftp_user : str
    ftp_pass : str
    base_dir : str

    model_config = SettingsConfigDict(
        env_file = ".env", 
        extra = "ignore"
        )


#for RabbitMQ
class RabbitSettings(BaseSettings):
    rabbitmq_host : str
    rabbitmq_port : int
    rabbitmq_user : str
    rabbitmq_pass : str
    rabbitmq_vhost : str
    queue_name : str

    model_config = SettingsConfigDict(
        env_file = ".env", 
        extra = "ignore"
        )


ftp_settings = FTPSettings()
rabbit_settings = RabbitSettings()