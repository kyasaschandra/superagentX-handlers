import logging
import os
from typing import Any

from superagentx.handler.base import BaseHandler
from superagentx.handler.decorators import tool
from superagentx.utils.helper import sync_to_async

logger = logging.getLogger(__name__)

class QuickBooksCustomerHandler(BaseHandler):
    """
    Handler for QuickBooks customer operations.
    """

    @tool
    async def create_customer(self, customer_data: dict[str, Any]) -> dict[str, Any]:
        """
        Create a new customer in QuickBooks.

        :param customer_data: Dictionary containing customer details.
        :return: Response from QuickBooks API.
        """
        logger.info("Creating customer with data: %s", customer_data)
        response = await sync_to_async(self.client.create_customer)(customer_data)
        return response

    @tool
    async def get_customer(self, customer_id: str) -> dict[str, Any]:
        """
        Retrieve a customer by ID from QuickBooks.

        :param customer_id: The ID of the customer to retrieve.
        :return: Customer details from QuickBooks API.
        """
        logger.info("Retrieving customer with ID: %s", customer_id)
        response = await sync_to_async(self.client.get_customer)(customer_id)
        return response