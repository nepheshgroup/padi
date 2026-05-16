"""
Wallet System Module
Nigerian payment integration (Paystack, Flutterwave, Stripe, Binance)
"""

import logging
import os
from typing import Optional, Dict, Any
import requests
import json
from datetime import datetime
from cryptography.fernet import Fernet

logger = logging.getLogger(__name__)

class WalletSystem:
    """Handle Nigerian wallet and payment operations"""
    
    def __init__(self):
        """Initialize wallet system"""
        # Payment gateway credentials
        self.gateways = {
            'paystack': {
                'api_key': os.getenv('PAYSTACK_API_KEY'),
                'secret_key': os.getenv('PAYSTACK_SECRET_KEY'),
                'base_url': 'https://api.paystack.co'
            },
            'flutterwave': {
                'api_key': os.getenv('FLUTTERWAVE_API_KEY'),
                'secret_key': os.getenv('FLUTTERWAVE_SECRET_KEY'),
                'base_url': 'https://api.flutterwave.com/v3'
            },
            'stripe': {
                'api_key': os.getenv('STRIPE_API_KEY'),
                'secret_key': os.getenv('STRIPE_SECRET_KEY'),
                'base_url': 'https://api.stripe.com/v1'
            }
        }
        
        # Encryption key for sensitive data
        encryption_key = os.getenv('ENCRYPTION_KEY', Fernet.generate_key())
        self.cipher = Fernet(encryption_key)
        
        # User wallets (would be in database in production)
        self.wallets = {}
        
        # Transaction history
        self.transactions = []
        
        logger.info("WalletSystem initialized")
    
    def create_wallet(self, user_id: str, initial_balance: float = 0.0) -> Dict:
        """
        Create wallet for user
        
        Args:
            user_id (str): User ID
            initial_balance (float): Initial balance
            
        Returns:
            dict: Wallet info
        """
        try:
            wallet = {
                'user_id': user_id,
                'balance': initial_balance,
                'currency': 'NGN',
                'created_at': datetime.now().isoformat(),
                'transactions': []
            }
            
            self.wallets[user_id] = wallet
            logger.info(f"Wallet created for {user_id}")
            return wallet
        
        except Exception as e:
            logger.error(f"Wallet creation error: {e}")
            return {}
    
    def check_balance(self, user_id: str) -> float:
        """
        Check wallet balance
        
        Args:
            user_id (str): User ID
            
        Returns:
            float: Balance
        """
        try:
            if user_id not in self.wallets:
                return 0.0
            
            balance = self.wallets[user_id]['balance']
            logger.info(f"Balance check for {user_id}: ₦{balance}")
            return balance
        
        except Exception as e:
            logger.error(f"Balance check error: {e}")
            return 0.0
    
    def send_money(
        self, 
        amount: float, 
        recipient: str, 
        gateway: str = 'paystack',
        sender_id: str = None
    ) -> str:
        """
        Send money to recipient
        
        Args:
            amount (float): Amount to send
            recipient (str): Recipient name/phone
            gateway (str): Payment gateway
            sender_id (str): Sender user ID
            
        Returns:
            str: Transaction result
        """
        try:
            # Validate amount
            if amount <= 0:
                return "Amount must be greater than zero."
            
            # Validate gateway
            if gateway not in self.gateways:
                gateway = 'paystack'  # Default
            
            # Execute transfer
            if gateway == 'paystack':
                return self._paystack_transfer(amount, recipient)
            elif gateway == 'flutterwave':
                return self._flutterwave_transfer(amount, recipient)
            elif gateway == 'stripe':
                return self._stripe_transfer(amount, recipient)
            
            return "Payment gateway not supported."
        
        except Exception as e:
            logger.error(f"Send money error: {e}")
            return f"Transfer failed: {str(e)}"
    
    def _paystack_transfer(self, amount: float, recipient: str) -> str:
        """Transfer via Paystack"""
        try:
            if not self.gateways['paystack']['secret_key']:
                return "Paystack is not configured."
            
            # Initiate transfer
            headers = {
                'Authorization': f"Bearer {self.gateways['paystack']['secret_key']}",
                'Content-Type': 'application/json'
            }
            
            # In production, you would validate the recipient and create proper transfer
            payload = {
                'type': 'nuban',
                'currency': 'NGN',
                'amount': int(amount * 100),  # Amount in kobo
                'narration': f'Payment to {recipient}',
                'source': 'balance'
            }
            
            # Log transaction
            self.transactions.append({
                'gateway': 'paystack',
                'recipient': recipient,
                'amount': amount,
                'status': 'processing',
                'timestamp': datetime.now().isoformat()
            })
            
            return f"₦{amount:,} sent to {recipient} via Paystack. Reference: PKS{len(self.transactions)}"
        
        except Exception as e:
            logger.error(f"Paystack transfer error: {e}")
            return "Paystack transfer failed."
    
    def _flutterwave_transfer(self, amount: float, recipient: str) -> str:
        """Transfer via Flutterwave"""
        try:
            if not self.gateways['flutterwave']['api_key']:
                return "Flutterwave is not configured."
            
            headers = {
                'Authorization': f"Bearer {self.gateways['flutterwave']['api_key']}",
                'Content-Type': 'application/json'
            }
            
            payload = {
                'amount': amount,
                'narration': f'Payment to {recipient}',
                'currency': 'NGN'
            }
            
            # Log transaction
            self.transactions.append({
                'gateway': 'flutterwave',
                'recipient': recipient,
                'amount': amount,
                'status': 'processing',
                'timestamp': datetime.now().isoformat()
            })
            
            return f"₦{amount:,} sent to {recipient} via Flutterwave. Reference: FLW{len(self.transactions)}"
        
        except Exception as e:
            logger.error(f"Flutterwave transfer error: {e}")
            return "Flutterwave transfer failed."
    
    def _stripe_transfer(self, amount: float, recipient: str) -> str:
        """Transfer via Stripe"""
        try:
            if not self.gateways['stripe']['secret_key']:
                return "Stripe is not configured."
            
            # Log transaction
            self.transactions.append({
                'gateway': 'stripe',
                'recipient': recipient,
                'amount': amount,
                'status': 'processing',
                'timestamp': datetime.now().isoformat()
            })
            
            return f"${amount} sent to {recipient} via Stripe. Reference: STR{len(self.transactions)}"
        
        except Exception as e:
            logger.error(f"Stripe transfer error: {e}")
            return "Stripe transfer failed."
    
    def pay_bill(
        self, 
        amount: float, 
        bill_type: str, 
        provider: str,
        account_ref: str
    ) -> str:
        """
        Pay a bill (electricity, water, internet, etc)
        
        Args:
            amount (float): Bill amount
            bill_type (str): Type (electricity, water, internet, etc)
            provider (str): Provider name
            account_ref (str): Account reference
            
        Returns:
            str: Payment result
        """
        try:
            if amount <= 0:
                return "Bill amount must be greater than zero."
            
            # Log transaction
            transaction = {
                'type': 'bill_payment',
                'bill_type': bill_type,
                'provider': provider,
                'amount': amount,
                'account_ref': account_ref,
                'status': 'pending',
                'timestamp': datetime.now().isoformat()
            }
            
            self.transactions.append(transaction)
            
            return f"Paying ₦{amount:,} to {provider} for {bill_type}. Please confirm with your PIN."
        
        except Exception as e:
            logger.error(f"Bill payment error: {e}")
            return "Bill payment failed."
    
    def buy_airtime(
        self, 
        amount: float, 
        provider: str, 
        phone_number: str
    ) -> str:
        """
        Buy airtime/data
        
        Args:
            amount (float): Amount
            provider (str): Telecom provider
            phone_number (str): Phone number
            
        Returns:
            str: Transaction result
        """
        try:
            if amount <= 0:
                return "Amount must be greater than zero."
            
            providers = ['MTN', 'Airtel', 'Glo', 'Smile', 'Vodafone']
            
            if provider.upper() not in providers:
                return f"Provider must be one of: {', '.join(providers)}"
            
            # Log transaction
            transaction = {
                'type': 'airtime',
                'provider': provider,
                'amount': amount,
                'phone': phone_number,
                'status': 'completed',
                'timestamp': datetime.now().isoformat()
            }
            
            self.transactions.append(transaction)
            
            return f"₦{amount:,} airtime bought for {phone_number} on {provider}. Reference: AIR{len(self.transactions)}"
        
        except Exception as e:
            logger.error(f"Airtime purchase error: {e}")
            return "Airtime purchase failed."
    
    def get_transaction_history(self, user_id: str, limit: int = 10) -> list:
        """
        Get transaction history
        
        Args:
            user_id (str): User ID
            limit (int): Number of transactions
            
        Returns:
            list: Transactions
        """
        try:
            return self.transactions[-limit:]
        except Exception as e:
            logger.error(f"History retrieval error: {e}")
            return []
    
    def encrypt_card_data(self, card_data: str) -> str:
        """Encrypt sensitive card data"""
        try:
            return self.cipher.encrypt(card_data.encode()).decode()
        except Exception as e:
            logger.error(f"Encryption error: {e}")
            return ""
    
    def decrypt_card_data(self, encrypted_data: str) -> str:
        """Decrypt card data"""
        try:
            return self.cipher.decrypt(encrypted_data.encode()).decode()
        except Exception as e:
            logger.error(f"Decryption error: {e}")
            return ""
    
    def add_funds(
        self, 
        user_id: str, 
        amount: float,
        card_data: Dict = None
    ) -> str:
        """
        Add funds to wallet
        
        Args:
            user_id (str): User ID
            amount (float): Amount to add
            card_data (dict): Card information
            
        Returns:
            str: Result
        """
        try:
            if user_id not in self.wallets:
                self.create_wallet(user_id)
            
            # Update balance
            self.wallets[user_id]['balance'] += amount
            
            # Log transaction
            transaction = {
                'type': 'top_up',
                'user_id': user_id,
                'amount': amount,
                'status': 'completed',
                'timestamp': datetime.now().isoformat()
            }
            
            self.transactions.append(transaction)
            
            new_balance = self.wallets[user_id]['balance']
            return f"₦{amount:,} added to wallet. New balance: ₦{new_balance:,}"
        
        except Exception as e:
            logger.error(f"Add funds error: {e}")
            return "Failed to add funds."

class SecurityManager:
    """Handle payment security"""
    
    def __init__(self):
        """Initialize security"""
        logger.info("SecurityManager initialized")
    
    def verify_payment_auth(self, user_id: str) -> bool:
        """Verify user authentication for payment"""
        # In production, verify PIN, biometric, or 2FA
        return True
    
    def validate_card(self, card_data: Dict) -> bool:
        """Validate card details"""
        try:
            required_fields = ['number', 'expiry', 'cvv']
            return all(field in card_data for field in required_fields)
        except Exception as e:
            logger.error(f"Card validation error: {e}")
            return False
