class Config():
    '''
    This is the example setting file.
    The user's setting file's name is `config.py`.
    '''

    '''
    --------------------
    Host and port of your server
    '''
    HOST = '0.0.0.0'
    PORT = 8000
    '''
    --------------------
    '''

    '''
    --------------------
    Game API's URL prefix
    '''
    GAME_API_PREFIX = ['/join/21', '/']
    '''
    --------------------
    '''

    '''
    --------------------
    Allowed game versions
    If it is blank, all are allowed.
    '''
    ALLOW_APPVERSION = []
    '''
    --------------------
    '''

    '''
    --------------------
    Setting of your link play server
    Please ensure that the settings on the side of Link Play server are consistent.
    '''
    # SET_LINKPLAY_SERVER_AS_SUB_PROCESS: If it is `True`, the link play server will run with the main server locally at the same time.
    SET_LINKPLAY_SERVER_AS_SUB_PROCESS = True
    # LINKPLAY_HOST: The address of the linkplay server based on the main server. If it is blank, the link play feature will be disabled.
    LINKPLAY_HOST = '0.0.0.0'
    LINKPLAY_UDP_PORT = 10900
    LINKPLAY_TCP_PORT = 10901
    LINKPLAY_AUTHENTICATION = 'my_link_play_server' # Change it and use long string for extra security.
    # LINKPLAY_DISPLAY_HOST: The address of the linkplay server based on the client. If it is blank, the host of link play server for the client will be obtained automatically.
    LINKPLAY_DISPLAY_HOST = ''
    LINKPLAY_TCP_SECRET_KEY = '1234567890' # change it
    '''
    --------------------
    '''

    '''
    --------------------
    SSL certificate path
    If left blank, use HTTP.
    '''
    SSL_CERT = ''  # *.pem
    SSL_KEY = ''  # *.key
    '''
    --------------------
    '''

    '''
    --------------------
    Current available maps in world mode
    '''
    AVAILABLE_MAP = []  # Ex. ['test', 'test2']
    '''
    --------------------
    '''

    '''
    --------------------
    Username and password of web background management page
    '''
    USERNAME = 'admin'
    PASSWORD = 'pass123' # Change it
    '''
    --------------------
    '''

    '''
    --------------------
    Session key of web background management page
    Use long string for extra security.
    '''
    SECRET_KEY = '1234567890' # Change it and use long string for extra security
    '''
    --------------------
    '''

    '''
    --------------------
    API interface full control permission Token
    If you don't want to use it, leave it blank.
    '''
    API_TOKEN = ''
    '''
    --------------------
    '''

    '''
    --------------------
    Song download address prefix
    If left blank, it will be obtained automatically.
    '''
    DOWNLOAD_LINK_PREFIX = ''  # http://***.com/download/
    '''
    --------------------
    '''
    
    
    '''
    --------------------
    Use this if you how it works.
    '''
    REMOTE_DOWNLOAD_OPTIONS = {
        'nginx': {
            # nginx secure_link
            'download_link_host': 'http://please.change.this.to.your.domain:port',
            'download_link_prefix': '/arcaea_server_download',
            'bundle_download_link_host': 'http://please.change.this.to.your.domain:port',
            'bundle_download_link_prefix': '/arcaea_server_bundle_download',
            'secret_key': 'nginx_secure_link_md5_secret_key',
        },
        's3': {
            'endpoint_url': 'https://s3.your-cloud.com',
            'aws_access_key_id': 'your_aws_access_key_id',
            'aws_secret_access_key': 'your_aws_secret_access_key',
            'config': {
                'signature_version': 's3v4',
                's3': {
                    'addressing_style': 'path'
                }
            },
            'region_name': 'us-east-1',
            'song_bucket_name': 'your_bucket_name',
            'bundle_bucket_name': 'your_bundle_bucket_name_which_can_be_same_as_bucket_name',
            'song_file_key_prefix': 'songs/',
            'bundle_file_key_prefix': 'bundles/',
        }
    }
    

    DOWNLOAD_TIMES_LIMIT = 3000
    DOWNLOAD_TIME_GAP_LIMIT = 1000
    '''
    --------------------
    '''
    
    '''
    --------------------
    The maximum number of devices allowed to log in Arcaea, minimum: 1
    '''
    LOGIN_DEVICE_NUMBER_LIMIT = 3
    '''
    If logging in from multiple applications on the same device is allowed
    Note that when this option is set to True, the next option automatically becomes False
    '''
    ALLOW_LOGIN_SAME_DEVICE = True
    '''
    When the number of login devices exceeds the maximum number of devices allowed to log in Arcaea within 24 hours, whether the account will be automatically banned (1 day, 3 days, 7 days, 15 days, 31 days)
    '''
    ALLOW_BAN_MULTIDEVICE_USER_AUTO = False
    '''
    --------------------
    '''

    '''
    --------------------
    If recording detailed server logs is enabled
    '''
    ALLOW_INFO_LOG = False
    ALLOW_WARNING_LOG = False
    '''
    --------------------
    '''

    '''
    --------------------
    The default amount of memories at the time of user registration
    '''
    DEFAULT_MEMORIES = 0
    '''
    --------------------
    '''
    
    '''
    --------------------
    For built in-game 'admin' account and make sure to set it
    first before running the server for the first time.
    '''
    DEFAULT_ADMIN_PASSWORD = "pass123"
    '''
    --------------------
    '''
    