import pytest

from config.config import CART_URL, INVENTORY_URL
from pages.components.footer import Footer
from pages.components.shopping_cart import ShoppingCart
from pages.components.side_menu import SideMenu


def test_TC_NAV_001_cart_visible_and_clickable(shopping_cart: ShoppingCart):
    assert shopping_cart.is_displayed(shopping_cart.CART_LINK), (
        "Cart link is not visible."
    )
    assert shopping_cart.is_clickable(shopping_cart.CART_LINK), (
        "Cart link is not clickable."
    )


def test_TC_NAV_002_cart_icon_opens_cart(shopping_cart: ShoppingCart):
    shopping_cart.open_cart()
    assert shopping_cart.wait_for_url(CART_URL), "Cart link did not open the cart page."


def test_TC_NAV_003_badge_hidden_cart_empty(shopping_cart: ShoppingCart):
    assert shopping_cart.is_not_displayed(shopping_cart.CART_BADGE), (
        "Cart badge is visible even with no added products."
    )


def test_TC_NAV_004_count_badge_counts_items(
    inventory_page, shopping_cart: ShoppingCart
):
    inventory_page.add_to_cart("Sauce Labs Backpack")

    assert shopping_cart.get_cart_count() == 1, (
        "Cart badge does not display the correct item count."
    )


def test_TC_NAV_005_footer_visible(footer: Footer):
    footer.scroll_into_view(footer.FOOTER_CONTAINER)

    assert footer.is_displayed(footer.FOOTER_CONTAINER), "Footer is not displayed."


def test_TC_NAV_006_copyright_text_displayed(footer: Footer):
    footer.scroll_into_view(footer.COPYRIGHT)
    text = footer.get_copyright_text()

    assert "Sauce Labs" in text, "Copyright text does not mention Sauce Labs."
    assert "All Rights Reserved" in text, (
        "Copyright text is missing 'All Rights Reserved'."
    )


@pytest.mark.parametrize(
    "locator,expected_urls",
    [
        pytest.param(Footer.X_LINK, ("x.com", "twitter.com"), id="TC-NAV-007-x"),
        pytest.param(
            Footer.FACEBOOK_LINK, ("facebook.com/saucelabs",), id="TC-NAV-008-facebook"
        ),
        pytest.param(
            Footer.LINKEDIN_LINK,
            ("linkedin.com/company/sauce-labs",),
            id="TC-NAV-009-linkedin",
        ),
    ],
)
def test_social_links_open_correct_site(footer: Footer, locator, expected_urls):
    footer.scroll_into_view(footer.FOOTER_CONTAINER)
    footer.open_social_link(locator)

    assert any(footer.wait_for_url_contains(url) for url in expected_urls), (
        f"Expected URL containing one of {expected_urls}, got {footer.get_current_url()}"
    )


def test_TC_NAV_010_open_side_menu(side_menu: SideMenu):
    side_menu.open_side_menu()

    assert side_menu.is_menu_open(), "Side menu was not displayed."


def test_TC_NAV_011_menu_links_visible_and_clickable(side_menu: SideMenu):
    side_menu.open_side_menu()

    for name, locator in side_menu.MENU_LINKS.items():
        assert side_menu.is_displayed(locator), f"{name} link is not visible."
        assert side_menu.is_clickable(locator), f"{name} link is not clickable."


def test_TC_NAV_012_close_side_menu(side_menu: SideMenu):
    side_menu.open_side_menu()

    assert side_menu.is_menu_open(), "Side menu failed to open."

    side_menu.close_side_menu()

    assert side_menu.is_menu_closed(), "Side menu was not successfully closed."


def test_TC_NAV_013_all_items_returns_to_inventory(side_menu: SideMenu):
    side_menu.open_side_menu()
    side_menu.all_items()

    assert side_menu.wait_for_url(INVENTORY_URL), (
        "All Items did not return to the inventory page."
    )


def test_TC_NAV_014_about_opens_sauce_labs(side_menu: SideMenu):
    side_menu.open_side_menu()
    side_menu.about()

    assert side_menu.wait_for_url("https://saucelabs.com/"), (
        "About did not open the Sauce Labs website."
    )


def test_TC_NAV_015_reset_app_state_clears_cart(
    inventory_page, shopping_cart: ShoppingCart, side_menu: SideMenu
):
    inventory_page.add_to_cart("Sauce Labs Backpack")

    assert shopping_cart.get_cart_count() == 1, "Product was not added to the cart."

    side_menu.open_side_menu()
    side_menu.reset_app_state()

    assert shopping_cart.is_not_displayed(shopping_cart.CART_BADGE), (
        "Cart badge is still displayed after reset."
    )
    assert shopping_cart.get_cart_count() == 0, (
        "Reset App State did not clear the cart."
    )


def test_TC_NAV_016_dynamic_catalog_opens_submenu(side_menu: SideMenu):
    side_menu.open_side_menu()
    side_menu.dynamic_catalog()

    for name, locator in side_menu.SUBMENU_LINKS.items():
        assert side_menu.is_displayed(locator), f"{name} is not listed in the submenu."
        assert side_menu.is_clickable(locator), f"{name} submenu link is not clickable."
        actual_text = side_menu.get_text(locator)
        assert actual_text == name, (
            f"Expected submenu link '{name}', but found '{actual_text}'."
        )

@pytest.mark.parametrize(
    "name,expected_url_part",
    [
        pytest.param(
            "Lazy Load",
            "https://www.saucedemo.com/dynamic-catalog-lazy-load.html",
            id="TC-NAV-017-lazy-load",
        ),
        pytest.param(
            "Spinner",
            "https://www.saucedemo.com/dynamic-catalog-spinner.html",
            id="TC-NAV-018-spinner",
        ),
        pytest.param(
            "Slider",
            "https://www.saucedemo.com/dynamic-catalog-slider.html",
            id="TC-NAV-019-slider",
        ),
    ],
)
def test_dynamic_catalog_links(side_menu: SideMenu, name, expected_url_part):
    side_menu.open_side_menu()
    side_menu.dynamic_catalog()
    side_menu.click_submenu_link(name)

    assert side_menu.wait_for_url_contains(expected_url_part), (
        f"{name} did not open the expected page."
    )


def test_TC_NAV_020_side_menu_works_on_every_page(
    shopping_cart: ShoppingCart, side_menu: SideMenu
):
    shopping_cart.open_cart()

    assert shopping_cart.wait_for_url(CART_URL), "Cart page failed to open."
    assert side_menu.is_clickable(side_menu.SIDE_MENU), (
        "Menu button is not ready on the cart page."
    )

    side_menu.open_side_menu()

    assert side_menu.is_menu_open(), "Side menu does not work on the cart page."


def test_TC_NAV_021_side_menu_after_refresh(side_menu: SideMenu):
    side_menu.open_side_menu()

    assert side_menu.is_menu_open(), "Side menu failed to open."

    side_menu.refresh_page()

    assert side_menu.wait_for_url(INVENTORY_URL), (
        "User was not retained on the inventory page after refresh."
    )

    assert side_menu.is_not_displayed(side_menu.ITEM_LIST), (
        "Side menu should be closed after refreshing the page."
    )
