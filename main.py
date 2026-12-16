#:import dp kivy.metrics.dp
#:import sp kivy.metrics.sp
#:import get_color_from_hex kivy.utils.get_color_from_hex


# ---- Стиль кнопок управления ----
<HoverCtrlBtn>:
    size_hint: (None, None)
    background_normal: ''
    background_down: ''
    background_color: 0, 0, 0, 0.45
    color: 1, 1, 1, 0.95
    font_size: sp(28)
    bold: True


# ==================== ГЛАВНЫЙ ЭКРАН ====================
<MainScreen>:
    FloatLayout:
        canvas.before:
            Color:
                rgba: get_color_from_hex('#005339')
            Rectangle:
                pos: self.pos
                size: self.size

        # ---- ФОН ----
        Image:
            source: "back.png"
            size_hint: (1, 1)
            pos_hint: {'x': 0, 'y': 0}
            allow_stretch: True
            keep_ratio: False

        # ---- Затемнение (светло: 0.05) ----
        Widget:
            size_hint: (1, 1)
            pos_hint: {'x': 0, 'y': 0}
            canvas:
                Color:
                    rgba: 0, 0, 0, 0.05
                Rectangle:
                    pos: self.pos
                    size: self.size

        # ---- Основной вертикальный контейнер ----
        BoxLayout:
            orientation: 'vertical'
            size_hint: (1, 1)
            pos_hint: {'x': 0, 'y': 0}
            padding: dp(20), dp(10), dp(20), dp(100)
            spacing: dp(4)

            Widget:
                size_hint_y: 0.16

            # ---- ЛОГОТИП ----
            BoxLayout:
                orientation: 'horizontal'
                size_hint_y: None
                height: dp(95)
                spacing: dp(0)

                Widget:
                    size_hint_x: 0.12

                Label:
                    text: "P"
                    font_name: "font.ttf"
                    color: get_color_from_hex('#610C0C')
                    font_size: sp(68)
                    size_hint_x: None
                    width: dp(55)
                Image:
                    source: "f2.png"
                    size_hint_x: None
                    width: dp(68)
                    allow_stretch: True
                    keep_ratio: True
                Label:
                    text: "KER"
                    font_name: "font.ttf"
                    color: get_color_from_hex('#610C0C')
                    font_size: sp(68)
                    size_hint_x: None
                    width: dp(160)

                Widget:
                    size_hint_x: None
                    width: dp(30)

                Label:
                    text: "H"
                    font_name: "font.ttf"
                    color: get_color_from_hex('#610C0C')
                    font_size: sp(68)
                    size_hint_x: None
                    width: dp(55)
                Image:
                    source: "f1.png"
                    size_hint_x: None
                    width: dp(68)
                    allow_stretch: True
                    keep_ratio: True
                Label:
                    text: "USE"
                    font_name: "font.ttf"
                    color: get_color_from_hex('#610C0C')
                    font_size: sp(68)
                    size_hint_x: None
                    width: dp(170)

                Widget:
                    size_hint_x: 0.12

            Widget:
                size_hint_y: 0.06

            # ---- time: ----
            Label:
                text: "time:"
                color: 1, 1, 1, 1
                font_size: sp(30)
                size_hint_y: None
                height: dp(36)

            # ---- Таймер ----
            Label:
                id: lbl_timer
                text: root.timer_text
                color: 1, 1, 1, 1
                font_size: sp(160)
                bold: True
                size_hint_y: None
                height: dp(175)

            Widget:
                size_hint_y: 0.14

            # ---- level N ----
            Label:
                text: root.level_text
                color: 0.9, 0.9, 0.9, 1
                font_size: sp(40)
                size_hint_y: None
                height: dp(48)

            # ---- SB/BB ----
            BoxLayout:
                orientation: 'horizontal'
                size_hint_y: None
                height: dp(76)
                spacing: dp(10)

                Widget:
                    size_hint_x: 0.16

                Label:
                    text: "SB/BB:"
                    color: 1, 1, 1, 1
                    font_size: sp(40)
                    size_hint_x: None
                    width: dp(170)

                Label:
                    text: root.blinds_text
                    color: 1, 1, 1, 1
                    font_size: sp(72)
                    bold: True
                    size_hint_x: None
                    width: dp(360)

                Widget:
                    size_hint_x: 0.16

            Widget:
                size_hint_y: None
                height: dp(10)

            # ---- next ----
            Label:
                text: root.next_text
                color: 0.85, 0.85, 0.85, 1
                font_size: sp(34)
                size_hint_y: None
                height: dp(44)

            Widget:
                size_hint_y: 0.22

        # ---- Слой падающих карт ----
        CardsLayer:
            id: cards_layer
            size_hint: (1, 1)
            pos_hint: {'x': 0, 'y': 0}

        # ---- ПАНЕЛЬ КНОПОК ВНИЗУ ----
        BoxLayout:
            orientation: 'horizontal'
            size_hint: (None, None)
            size: dp(600), dp(86)
            pos_hint: {'center_x': 0.5, 'y': 0.03}
            spacing: dp(18)

            HoverCtrlBtn:
                text: "<<"
                on_release: root.prev_level()

            HoverCtrlBtn:
                id: btn_play
                text: root.play_icon
                focus: True
                on_release: root.toggle_timer()

            HoverCtrlBtn:
                text: ">>"
                on_release: root.next_level()

            HoverCtrlBtn:
                text: "MENU"
                font_size: sp(20)
                on_release: root.open_settings()


# ==================== ЭКРАН НАСТРОЕК ====================
<SettingsScreen>:
    canvas.before:
        Color:
            rgba: get_color_from_hex('#005339')
        Rectangle:
            pos: self.pos
            size: self.size

    BoxLayout:
        orientation: 'vertical'
        padding: dp(40)
        spacing: dp(12)

        Label:
            text: "НАСТРОЙКИ СТРУКТУРЫ"
            color: 1, 1, 1, 1
            font_size: sp(30)
            bold: True
            size_hint_y: None
            height: dp(50)

        BoxLayout:
            orientation: 'vertical'
            spacing: dp(8)
            size_hint_y: 0.8

            BoxLayout:
                orientation: 'horizontal'
                spacing: dp(16)
                size_hint_y: None
                height: dp(50)
                Label:
                    text: "Стартовый SB:"
                    color: 1, 1, 1, 1
                    font_size: sp(20)
                    size_hint_x: 0.5
                TextInput:
                    id: inp_sb
                    text: "100"
                    input_filter: 'int'
                    multiline: False
                    font_size: sp(20)
                    size_hint_x: 0.5

            BoxLayout:
                orientation: 'horizontal'
                spacing: dp(16)
                size_hint_y: None
                height: dp(50)
                Label:
                    text: "Стартовый BB:"
                    color: 1, 1, 1, 1
                    font_size: sp(20)
                    size_hint_x: 0.5
                TextInput:
                    id: inp_bb
                    text: "100"
                    input_filter: 'int'
                    multiline: False
                    font_size: sp(20)
                    size_hint_x: 0.5

            BoxLayout:
                orientation: 'horizontal'
                spacing: dp(16)
                size_hint_y: None
                height: dp(50)
                Label:
                    text: "Длительность уровня (мин):"
                    color: 1, 1, 1, 1
                    font_size: sp(20)
                    size_hint_x: 0.5
                TextInput:
                    id: inp_level_min
                    text: "15"
                    input_filter: 'int'
                    multiline: False
                    font_size: sp(20)
                    size_hint_x: 0.5

            BoxLayout:
                orientation: 'horizontal'
                spacing: dp(16)
                size_hint_y: None
                height: dp(50)
                Label:
                    text: "Длительность перерыва (мин):"
                    color: 1, 1, 1, 1
                    font_size: sp(20)
                    size_hint_x: 0.5
                TextInput:
                    id: inp_break_min
                    text: "10"
                    input_filter: 'int'
                    multiline: False
                    font_size: sp(20)
                    size_hint_x: 0.5

            BoxLayout:
                orientation: 'horizontal'
                spacing: dp(16)
                size_hint_y: None
                height: dp(50)
                Label:
                    text: "Уровней до перерыва:"
                    color: 1, 1, 1, 1
                    font_size: sp(20)
                    size_hint_x: 0.5
                TextInput:
                    id: inp_per_break
                    text: "5"
                    input_filter: 'int'
                    multiline: False
                    font_size: sp(20)
                    size_hint_x: 0.5

            BoxLayout:
                orientation: 'horizontal'
                spacing: dp(16)
                size_hint_y: None
                height: dp(50)
                Label:
                    text: "Всего уровней:"
                    color: 1, 1, 1, 1
                    font_size: sp(20)
                    size_hint_x: 0.5
                TextInput:
                    id: inp_max_levels
                    text: "30"
                    input_filter: 'int'
                    multiline: False
                    font_size: sp(20)
                    size_hint_x: 0.5

            BoxLayout:
                orientation: 'horizontal'
                spacing: dp(16)
                size_hint_y: None
                height: dp(50)
                Label:
                    text: "Падающие карты:"
                    color: 1, 1, 1, 1
                    font_size: sp(20)
                    size_hint_x: 0.5
                CheckBox:
                    id: chk_anim
                    active: True
                    size_hint_x: 0.5

        Label:
            id: lbl_status
            text: ""
            color: get_color_from_hex('#00d9a3')
            font_size: sp(18)
            size_hint_y: None
            height: dp(28)

        BoxLayout:
            orientation: 'horizontal'
            spacing: dp(12)
            size_hint_y: None
            height: dp(70)

            Button:
                text: "ПО УМОЛЧАНИЮ"
                font_size: sp(16)
                on_release: root.reset_defaults()

            Button:
                text: "ОТМЕНА"
                font_size: sp(18)
                on_release: root.back_to_main()

            Button:
                text: "СОХРАНИТЬ И ВЫЙТИ"
                font_size: sp(18)
                background_color: 0, 0.85, 0.64, 1
                on_release: root.apply_and_back()
