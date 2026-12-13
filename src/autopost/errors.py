class PublishError(Exception):
    """인스타그램이 게시를 거절했을 때 나는 에러."""


class AccountError(PublishError):
    """글이 아니라 계정이나 앱의 문제 (차단, 호출 한도, 토큰). 글은 대기 상태로 두고 실행을 멈춘다."""


class AuthError(AccountError):
    """토큰이 만료되었거나 잘못됨. 사람이 토큰을 바꿔야 하는 문제."""


class AddError(Exception):
    """큐에 넣을 수 없는 글. 큐는 건드리지 않고 이유를 알려 준다."""
