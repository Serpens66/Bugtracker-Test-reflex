import reflex as rx
from app.states.auth_state import AuthState


def login_modal() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.h2("Login", class_name="text-2xl font-bold text-gray-900"),
                    class_name="mb-6",
                ),
                rx.el.form(
                    rx.cond(
                        AuthState.login_error != "",
                        rx.el.div(
                            AuthState.login_error,
                            class_name="text-sm text-red-600 bg-red-50 p-3 rounded-lg mb-4",
                        ),
                    ),
                    rx.el.div(
                        rx.el.label(
                            "Username",
                            class_name="block text-sm font-semibold text-gray-700 mb-1",
                        ),
                        rx.el.input(
                            name="username",
                            class_name="w-full px-4 py-2 border border-gray-300 rounded-lg outline-none",
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.el.label(
                            "Password",
                            class_name="block text-sm font-semibold text-gray-700 mb-1",
                        ),
                        rx.el.input(
                            name="password",
                            type="password",
                            class_name="w-full px-4 py-2 border border-gray-300 rounded-lg outline-none",
                        ),
                        class_name="mb-6",
                    ),
                    rx.el.div(
                        rx.el.button(
                            "Cancel",
                            type="button",
                            on_click=AuthState.toggle_login_modal,
                            class_name="px-4 py-2 text-sm font-semibold text-gray-600",
                        ),
                        rx.el.button(
                            "Login",
                            type="submit",
                            class_name="px-6 py-2 text-sm font-semibold text-white bg-indigo-600 rounded-lg",
                        ),
                        class_name="flex justify-end gap-3",
                    ),
                    on_submit=AuthState.login,
                    reset_on_submit=True,
                ),
                rx.el.div(
                    rx.el.p(
                        "Don't have an account? ",
                        rx.el.button(
                            "Register",
                            type="button",
                            on_click=AuthState.toggle_register_modal,
                            class_name="text-indigo-600 font-bold hover:underline",
                        ),
                        class_name="text-sm text-gray-500 text-center mt-4",
                    )
                ),
                class_name="bg-white p-8 rounded-2xl shadow-2xl w-full max-w-md relative",
            ),
            class_name="fixed inset-0 z-50 flex items-center justify-center p-4 bg-gray-900/60 backdrop-blur-sm",
        ),
        class_name=rx.cond(AuthState.show_login_modal, "block", "hidden"),
    )


def register_modal() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.h2("Register", class_name="text-2xl font-bold text-gray-900"),
                    class_name="mb-6",
                ),
                rx.el.form(
                    rx.cond(
                        AuthState.register_error != "",
                        rx.el.div(
                            AuthState.register_error,
                            class_name="text-sm text-red-600 bg-red-50 p-3 rounded-lg mb-4",
                        ),
                    ),
                    rx.el.div(
                        rx.el.label(
                            "Username",
                            class_name="block text-sm font-semibold text-gray-700 mb-1",
                        ),
                        rx.el.input(
                            name="username",
                            class_name="w-full px-4 py-2 border border-gray-300 rounded-lg outline-none",
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.el.label(
                            "Password",
                            class_name="block text-sm font-semibold text-gray-700 mb-1",
                        ),
                        rx.el.input(
                            name="password",
                            type="password",
                            class_name="w-full px-4 py-2 border border-gray-300 rounded-lg outline-none",
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.el.label(
                            "Confirm Password",
                            class_name="block text-sm font-semibold text-gray-700 mb-1",
                        ),
                        rx.el.input(
                            name="confirm_password",
                            type="password",
                            class_name="w-full px-4 py-2 border border-gray-300 rounded-lg outline-none",
                        ),
                        class_name="mb-6",
                    ),
                    rx.el.div(
                        rx.el.button(
                            "Cancel",
                            type="button",
                            on_click=AuthState.toggle_register_modal,
                            class_name="px-4 py-2 text-sm font-semibold text-gray-600",
                        ),
                        rx.el.button(
                            "Register",
                            type="submit",
                            class_name="px-6 py-2 text-sm font-semibold text-white bg-indigo-600 rounded-lg",
                        ),
                        class_name="flex justify-end gap-3",
                    ),
                    on_submit=AuthState.register,
                    reset_on_submit=True,
                ),
                rx.el.div(
                    rx.el.p(
                        "Already have an account? ",
                        rx.el.button(
                            "Login",
                            type="button",
                            on_click=AuthState.toggle_login_modal,
                            class_name="text-indigo-600 font-bold hover:underline",
                        ),
                        class_name="text-sm text-gray-500 text-center mt-4",
                    )
                ),
                class_name="bg-white p-8 rounded-2xl shadow-2xl w-full max-w-md relative",
            ),
            class_name="fixed inset-0 z-50 flex items-center justify-center p-4 bg-gray-900/60 backdrop-blur-sm",
        ),
        class_name=rx.cond(AuthState.show_register_modal, "block", "hidden"),
    )