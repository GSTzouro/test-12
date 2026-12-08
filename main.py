from flet import *

def main(page:Page):
    #window pdropertis

    page.title='mekki'
    page.window.height=740
    page.window.width=390
    page.window.top=10
    page.window.left=960
    page.vertical_alignment='center'
    page.horizontal_alignment='center'

    #addpar
    page.appbar=AppBar(
        bgcolor='red',
        title=Text('shop'),
        center_title=True,
        leading=Icon(Icons.HOME),
        leading_width=40,
        actions=[
            IconButton(icons.NOTIFICATIONS),
            PopupMenuButton(
                items=[
                    PopupMenuItem(text='الملف الشخصي '),
                    PopupMenuItem(text='اعدادات التطبيق'),
                    PopupMenuItem('خواص التطبيق'),
                    PopupMenuItem(),
                    PopupMenuItem('اغلاق التطبيق')

                ]
            )
        ]
        )
    #((((((((((((((((Tools))))))))))))))))
    def show(self):
        v1=en1.value
        v2=en2.value
        if v1 == 'mekkiboudadi@gmail.com' and v2=='mekki':
            alert1=AlertDialog(
                title=Text('welcome admin',size=18,color='green')
            )
            page.overlay.append(alert1)
            alert1.open=True
            page.update()
        else :
            alert2=AlertDialog(
                title=Text('erorr enter',size=18,color=colors.RED)
            )
            page.overlay.append(alert2)
            alert2.open=True
            page.update()
    #(((((((((((((((add image)))))))))))))))
    en1=TextField(label='email',icon=icons.EMAIL)
    en2=TextField(label='password',icon=icons.PASSWORD,password=True,can_reveal_password=True)
    page.add(Image(src='image2.jpg',width=390),Text('لوحة تسجيل الدخول ',color=colors.AMBER,size=24),en1,en2
             )   
    #(((((((((((((((((((((Add Button)))))))))))))))))))))
    page.add()

    #(((((((((((((((BUttonBar)))))))))))))))
    page.navigation_bar=CupertinoNavigationBar(

        bgcolor=colors.RED,
        inactive_color=colors.BLACK, 
        destinations=[
            NavigationBarDestination(icon=icons.CALL,label='اتصال'),
            NavigationBarDestination(icon=icons.CAMERA,label='كمرة',),
            NavigationBarDestination(icon=icons.CONTACT_PHONE,label='جهات اتصال')
        ]
    )

    page.update()
app(main)
