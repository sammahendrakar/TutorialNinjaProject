import os
import configparser

config=configparser.RawConfigParser()
config.read(os.path.join(os.getcwd(),"configurations","config.ini"))

class ReadConfig:
    @staticmethod
    def getURL():
        url=config.get('commonInfo','baseURL')
        return url
    
    @staticmethod
    def getEmail():
        emailID=config.get('commonInfo','email')
        return emailID
    
    @staticmethod
    def getPassword():
        password=config.get('commonInfo','password')
        return password
    @staticmethod
    def getFilePath():
        path=config.get('commonInfo','path')
        return path
    
    @staticmethod
    def getProductValue():
        product=config.get('commonInfo','product')
        return product

    
